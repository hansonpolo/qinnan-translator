# 架构、数据库与主要 API

本文档供二次开发与验收检查使用。数据库 DDL 的唯一事实来源是 `app/db.py` 中的 `SCHEMA_SQL`；接口实现位于 `app/api/`，由 `app/main.py` 挂载。

## 1. 技术栈与进程结构

- 后端：Python 3.10+ / FastAPI / SQLite（WAL）/ PyMuPDF / 标准库 DOCX 解析与 OOXML 导出。
- 前端：原生 HTML/CSS/JavaScript，由 FastAPI 静态托管在 `app/web/`，无构建步骤。
- 后台任务：`app/jobs_manager.py` 使用守护线程启动文件解析、OCR、训练流水线、最终测试和翻译任务；状态逐块/逐步骤写入 SQLite，支持刷新页面后恢复。
- 文件存储：`QINNAN_DATA_DIR`（默认 `qinnan/data/`）下的 `originals/`、`pages`（入库）、`jobs/<job_id>/`、`style_packs/<pack_id>/`、`exports/`、`imports/`。
- 模型接入：`app/providers/client.py` 使用 OpenAI 兼容 HTTP 接口；API Key 用 `app/security.py` 的 Fernet 加密保存。

## 2. 数据库表概览

| 表 | 用途 |
| --- | --- |
| `model_configs` | 六类模型角色的 Base URL、加密 Key、模型名、温度、max tokens、自定义参数。 |
| `files` | 两类文件（`source` 待翻译文献 / `corpus` 训练语料）的原始路径、SHA-256、真实类型、页数、状态、元数据、重复关系。 |
| `pages` | 每页的文本层、OCR 文本、人工校订文本、来源模式、OCR 状态、章节/作品和版式元数据。 |
| `segments` | 全局文件分段结果：作品、章节、页码范围、段落号、清洗文本、内容分类、场景标签、是否纳入、指纹。 |
| `training_jobs` | 训练任务配置、作家键、目标、流程类型、状态、阶段、进度、当前包、测试锁定/复用标记。 |
| `job_steps` | 十个训练步骤的状态、尝试次数、统计 JSON、产物路径 JSON、错误和时间。 |
| `job_files` | 任务选择的文件、页范围和文件级报告快照。 |
| `job_segments` | 训练任务的不可变语料快照、数据集归属（train/val/test/excluded）、隔离元数据。 |
| `dataset_units` | 整部作品或非连续章节/页码块的划分单元、页码、segment ID 列表、指纹、分配理由和限制。 |
| `leakage_checks` | 完全重复与近重复检查结果。 |
| `pairs` | 仅训练集的“合成普通中文输入 → 真实作家目标”样本对、模型/方法、QC、来源页码、性质标记和元数据。 |
| `rules` | 本地/LLM/假设/人工规则的完整结构化字段、出处、支持数、证据等级、状态、证据 JSON；`pack_id` 为空表示任务工作区规则，非空表示已复制进具体风格包版本。 |
| `exemplars` | 仅训练集的样例、上下文、出处、场景标签；`pack_id` 为空表示任务池，非空表示包版本副本。 |
| `packs` | 风格包版本、`pack_key`、版本号、状态、目录、manifest、组件哈希、测试锁定和测试夹具标记。 |
| `evaluation_runs` | 验证/最终测试/翻译评估运行、集别、状态、汇总 JSON、报告路径、测试集复用标记。 |
| `evaluation_cases` | 评估案例输入、真实参考译文、来源定位、案例指标。 |
| `evaluation_outputs` | `plain/bare/generic/pack/other_pack` 等臂的输出、模型、包、检索 ID、指标、调用 ID 和错误。 |
| `blind_sessions` | 盲评会话、随机标签映射（服务端保存，开放 API 不返回 arm）、维度、揭盲状态。 |
| `blind_reviews` | 评审人、分数 JSON、评论和时间。 |
| `translation_jobs` | 文献翻译任务、源文件、风格包版本快照、流程模式、术语表、滚动摘要、进度和错误。 |
| `translation_chunks` | 分块原文、第一阶段普通中文、第二阶段风格译文、状态、检索规则/样例、一致性检查、调用 ID。 |
| `model_calls` | 每次模型调用的用途、阶段、任务、模型、包版本、脱敏请求、响应、token、延迟、错误；不保存 Authorization 头。 |
| `job_logs` | 训练/翻译等任务的时间线日志。 |
| `artifacts` | 任务步骤产物文件索引（JSON/JSONL/MD 等）。 |
| `exports` | 翻译导出与风格包导出记录。 |

## 3. 任务状态机

### 文件 `files.status`

`uploaded → parsing → ready`；扫描页进入 `needs_ocr`，OCR 中为 `ocr_running`，部分失败为 `ocr_partial_failed`，解析失败为 `failed`。人工校订保存后会重新分段并回到 `ready`（若仍有缺文本扫描页则保持 `needs_ocr`）。

### 训练任务 `training_jobs.status`

- `draft`：已创建未启动。
- `running`：后台流水线执行中。
- `waiting_config`：缺少必需模型配置；配置后可从失败/等待步骤恢复。
- `awaiting_confirmation`：验证校准完成，等待人工复核、冻结最终测试或发布。
- `failed`：某步骤失败；错误写入 `training_jobs.error` 与 `job_steps.error`，已完成步骤跳过，可恢复。
- `cancelling → cancelled`：用户取消；已完成产物保留。
- `published`：用户确认发布 `1.0.0` 风格包。

`job_steps.status`：`pending → running → completed`；异常为 `failed`，等待模型为 `waiting`。`final_test` 默认不随主流水线自动执行，必须由用户冻结候选后触发；成功后步骤为 `completed`。

### 风格包 `packs.status`

`calibrating`（候选构建）→ `superseded_by_report`（已被含验证报告的新版本替代）→ `awaiting_confirmation` → `frozen_for_test` → `tested_awaiting_publish` → `published`；旧发布版可变为 `deprecated`，导入包为 `imported`，校准替代版本为 `superseded_by_calibration`。

### 翻译任务 `translation_jobs.status`

`draft → running → completed`；单块失败会形成 `failed` 或 `partially_failed`，成功块持久化，可“开始/恢复未完成块”。取消为 `cancelling → cancelled`。`translation_chunks.status`：`pending → stage1_running → stage2_running → completed/failed`。

### 评估与盲评

`evaluation_runs.status`：`running → completed/failed`。`blind_sessions.status`：`open → revealed`（也可关闭）。最终测试报告存在后，API 会阻止再次启动同一任务的最终测试，避免重复刷分。

## 4. 主要 API

完整 OpenAPI：运行服务后访问 `/api/docs` 或 `/api/openapi.json`。下列按组列出主要路径。

### 系统与配置

- `GET /api/health`：本地计数、OCR 可用性、已配置角色数；不发起生成模型调用。
- `GET /api/config/roles`：六类角色、当前配置（不含 Key 明文）。
- `POST /api/config/models`：新建/更新角色配置；`api_key` 留空表示保持原 Key。
- `DELETE /api/config/models/{id}`。
- `POST /api/config/test`：用表单或已存配置发送最小请求测试连通性。
- `GET /api/history`、`GET /api/model-calls`、`GET /api/model-calls/{id}`。

### 文件、OCR 与人工校订

- `POST /api/files/upload?kind=source|corpus`：原始请求体上传，文件名通过 `X-Filename` 或 `filename` 查询参数传递；两类入口分离。
- `GET /api/files?kind=source|corpus`、`GET /api/files/{id}`。
- `POST /api/files/{id}/parse`：重新提取/分段。
- `POST /api/files/{id}/ocr`：本机 OCR，body 可含 `page_ranges`、`only_missing`。
- `GET /api/files/{id}/pages/{page_number_1based}`、`PUT /api/files/{id}/pages/{page_number_1based}`：读取/保存人工校订。
- `PATCH /api/files/segments/{segment_id}`：人工修改分类、纳入状态、场景标签。
- `POST /api/files/{id}/exclude`、`GET /api/files/ocr-status`。

### 训练任务与产物

- `POST /api/training/estimate`：按所选文件/范围估算字数、分块、调用次数、token 与费用风险。
- `POST /api/training/jobs`、`GET /api/training/jobs`、`GET /api/training/jobs/{id}`。
- `POST /api/training/jobs/{id}/start`（也用于恢复）、`POST /api/training/jobs/{id}/cancel`。
- `GET /api/training/jobs/{id}/logs|files|units|segments|pairs|rules|exemplars|artifacts`。
- `GET /api/training/artifacts/{artifact_id}/content|download`。
- `PATCH /api/training/rules/{rule_id}`：人工编辑任务工作区规则。
- `POST /api/training/jobs/{id}/calibrate`：保存反馈并重置包生成/验证步骤以生成新版本。
- `POST /api/training/jobs/{id}/freeze-final`：冻结候选并在测试集运行一次。
- `POST /api/training/jobs/{id}/publish`：用户显式确认后生成含报告的 `1.0.0` 发布包。

### 风格包

- `GET /api/packs?writer_key=&status_filter=`、`GET /api/packs/{id}`、`GET /api/packs/{id}/rules|exemplars`。
- `GET /api/packs/{id}/export`：导出 zip。
- `POST /api/packs/import`：导入 zip（原始请求体）。
- `POST /api/packs/{id}/status`：发布、回滚、废弃；缺少最终测试报告的任务包会被拒绝。

### 文献翻译

- `POST /api/translations/estimate`：估算分块数与两阶段调用数。
- `POST /api/translations/jobs`：选择源文件与已发布包；林纾包强制 `flow_mode=two_stage`。
- `POST /api/translations/jobs/{id}/start|cancel`、`GET /api/translations/jobs`、`GET /api/translations/jobs/{id}`。
- `PUT /api/translations/chunks/{chunk_id}`：保存人工修订；`PUT /api/translations/chunks/{chunk_id}/rating`。
- `POST /api/translations/jobs/{id}/export`：导出 TXT/Markdown/DOCX；`GET /api/exports/{export_id}/download`。

### 评估与盲评

- `GET /api/evaluations?job_id=`、`GET /api/evaluations/{run_id}`。
- `POST /api/evaluations/{run_id}/blind-sessions`。
- `GET /api/blind-sessions`、`GET /api/blind-sessions/{id}`（开放状态隐藏 arm/model/pack）。
- `POST /api/blind-sessions/{id}/reviews`、`POST /api/blind-sessions/{id}/reveal`。

## 5. 可追溯性与安全设计

- 规则 `source_segment_id`、`source_work/chapter/page` 可回溯到 `job_segments.segment_id` 与原始 `segments`/`pages`。
- 风格包内 `manifest.json` 保存源文件 SHA-256、数据集单元指纹、组件文件哈希和模型用途汇总；`lineage.json` 保存步骤状态与调用统计。
- `model_calls.request_json` 只保存请求体；Authorization 头不入库。错误信息和 URL 经 `redact_secrets`/`sanitize_url` 处理。
- 风格包导出仅打包包目录；导入扫描 `sk-...`、`Authorization: Bearer ...`、`api_key_encrypted` 等明显密钥字段。
- 最终测试集不进入 `pairs`、`exemplars`、检索索引或规则上下文；评估器在运行前执行 `assert_pack_isolation`。

## 6. 扩展新服务商

当前协议字段为 `openai_compatible`。新增服务商可在 `app/providers/client.py` 中实现新的 protocol 分支或适配器，并在 `ROLE_LABELS`/前端协议下拉中注册；任务日志、加密存储、调用留痕和包血缘可复用。嵌入服务已通过 `embeddings()` 函数预留独立配置与本地降级。
