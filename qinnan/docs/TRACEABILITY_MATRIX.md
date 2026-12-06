# 需求—模块—测试追溯矩阵

## 交付物对应

| 交付物 | 主要实现 |
| --- | --- |
| 语料清洗与来源标注模块 | `app/parsers/cleaner.py`、`app/parsers/service.py`、`app/api/files_routes.py` |
| 训练任务及状态管理模块 | `app/training/store.py`、`app/training/runner.py`、`app/jobs_manager.py`、`app/api/training_routes.py` |
| 训练/验证/最终测试划分与泄漏检查 | `app/analysis/splitting.py`（`assign_dataset`、`check_leakage`） |
| 文体统计模块 | `app/analysis/features.py` |
| 普通中文伪平行样本构造 | `runner.step_pseudo_pairs`、`app/analysis/normalizer.py`、`pairs` 表 |
| 候选规则提取、原文回查和置信度 | `app/analysis/mining.py`、`app/training/hypotheses.py`、`runner.step_rule_extraction/step_rule_verification` |
| 样例库与检索索引 | `app/analysis/retrieval.py`、`runner.step_exemplar_index`、`translation/runtime.py` |
| 风格包生成、导入、导出、发布、版本 | `app/training/packager.py`、`app/api/pack_routes.py`、`packs` 表与 `data/style_packs/` |
| 第二阶段风格包加载与检索调用 | `app/translation/runtime.py`（`load_pack_bundle`、`select_rules`、`retrieve_exemplars`、`style_transfer`） |
| 基线对比、最终测试、人工盲评 | `app/training/evaluator.py`、`app/api/evaluation_routes.py` |
| 林纾风格包数据结构模板 | `docs/templates/style-pack-linshu.template.json` |
| 自定义作家风格包模板 | `docs/templates/style-pack-custom-writer.template.json` |
| 数据库结构、任务状态、主要 API | `app/db.py`、`docs/ARCHITECTURE_AND_API.md` |
| 小规模合法测试语料与端到端测试 | `tests/fixtures/`、`scripts/e2e_check.py`、`scripts/mock_provider.py`、`tests/test_qinnan.py` |
| 训练报告与翻译评估报告模板 | `docs/templates/training-report-template.md`、`docs/templates/translation-evaluation-report-template.md` |

## P0 验收点与自动化覆盖

| P0 点 | 实现/证据 | 测试 |
| --- | --- | --- |
| 真实两阶段林纾翻译 | `translation/runner.py` 每块先 `normal_translate` 再 `style_transfer`；`flow_type=two_stage_required` 禁止 direct | `Test03LinTrainingAndTranslation.test_d_two_stage_long_text_export_and_order`；`e2e_check.py` 链路一 |
| 无默认生成模型，用户配置 API | `providers/client.py` 无默认 Key/Base URL；六角色配置；未配置抛 `ModelNotConfiguredError` | `Test03.test_a_pause_for_missing_style_model_then_resume`、`Test05.test_b...missing_role` |
| 真实语料训练流水线 | 十步 `STEP_DEFS`，每步产物落 `data/jobs/<id>/`，非一次性总结 | `Test03` 全流程；`e2e_check.py` |
| 训练/验证/测试隔离 | 先划分后统计/样本/规则/索引；`assert_pack_isolation` | `Test02`、`Test03.test_b...isolation_records`、e2e `check_isolation` |
| 普通中文→林纾真实译文样本对 | `pairs` 表与 `pairs.jsonl`，输入/目标性质元数据 | `Test03.test_b_pairs...`；e2e 断言 |
| 可检查、可加载、可版本化风格包 | 不可变包目录、manifest、组件哈希、DB 版本、导入导出 | `Test03.test_c/test_e`；e2e 导入导出 |
| 文件解析、必要 OCR、翻译、导出闭环 | `parsers/`、`translation/`、`translation/export.py` | `Test01`、`Test03.test_d` |
| 其他作家独立训练和调用 | 独立 `writer_key`、包、索引；原创 direct 模式 | `Test04OtherWriterIndependent`；e2e 链路二 |
| 基线对照、最终测试、失败案例 | `evaluator.py` 四臂 + 可选他作家包；失败案例 JSON/MD | `Test03.test_c`、`Test04.test_b`；e2e 盲评 |
| 密钥安全与结果真实性 | 加密 Key、调用日志脱敏、包导出扫描、Mock 显式标记 | `Test05.test_a...`；e2e 安全扫描 |

## 工程测试覆盖索引

- 文本型/扫描型 PDF 不同路径：`Test01FileParsing.test_text_pdf_path`、`test_scanned_pdf_manual_correction`。
- OCR 失败、部分页失败、重试、人工校正：`test_ocr_partial_failure_then_retry`、`test_scanned_pdf_manual_correction`。
- 文件重复、格式伪装、空文件、超大文件：`test_text_duplicate...`、`test_docx_disguised_as_txt`、`test_empty_ole_and_corrupt_pdf`、`test_oversize_limit`。
- 未配置 API、错误密钥、超时、限流、中途取消：`Test03.test_a`、`Test05.test_b...`、`Test03.test_f_cancel_check`。
- 训练任务创建、断点恢复、失败重跑、版本生成：`Test03.test_a...resume`、`test_c...publish`、`test_e...rollback`。
- 隔离与近重复：`Test02SplitAndLeakage`、`Test03.test_b...`。
- 伪平行来源标记：`Test03.test_b...`。
- 规则出处回查：同一测试中 `source_segment_id/source_page/positive_example` 断言。
- 包导入/导出/发布/回滚/独立加载：`Test03.test_e...`、`Test04`。
- 林纾两阶段真实调用顺序与包使用：`Test03.test_d...` 查询 `model_calls.rowid`、`pack_id`、`ref_id`。
- 长文一致性：长文本多块任务、术语/摘要字段与逐块调用记录。
- 导出内容、章节顺序、编码：TXT/Markdown/DOCX 下载与 DOCX XML 检查。
- 密钥不出现在日志、导出物、测试快照：`Test05.test_a...` 扫描整个临时数据目录。
- 另一位作家不加载林纾证据：`Test04.test_b...` 扫描导出包中的林纾作品/姓名关键词。

## 已知验证边界

- 自动化端到端使用显式 Mock Provider，只证明编排、数据血缘、隔离、API 和前端链路；不证明真实大模型的文学翻译质量。
- 真实林纾全集未在本次环境完成全量训练；附件解析冒烟结果与测试夹具来源见 `README.md` “真实附件与语料状态”。
- 当前环境未安装 OCR 引擎；扫描 PDF 路径通过人工校订与 Mock OCR 单元测试覆盖，真实中文 OCR 质量需安装引擎后验收。
