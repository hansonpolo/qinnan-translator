# 风格模型重构、研究规范层与页面工程修复报告（2026-11-21）

## 0. 结论与等级

- 本轮在现有 `qinnan` 工程与 21 个历史/候选/导入风格包上直接修改、导入测试与浏览器验证；没有清空或覆盖旧任务。
- **研究规范层已落地**：林纾包 10 条研究指导规则（钱锺书、郑振铎分层来源），胡适卷导言 3 条可选规则，朱生豪译文卷前言 3 条可选规则；鲁迅、朱生豪情书未提供独立研究论文，保持“仅原文规则 + 可选通用研究原则”，不虚构研究观点。
- **生成模式已区分**：`faithful_translation`（忠实翻译）、`strict_faithful`（严格忠实）、`lin_adaptive_retelling`（仅林纾包、显式授权的演述/译写模式）。
- **五臂验证已补齐并入库**：plain / bare / generic / pack（原文规则）/ research（研究规范臂），仅在林纾验证集 6 例上运行；**没有重跑已锁定的最终测试**。
- **风格包页面已修复并经 Chromium 实测**：21 个包均列出，详情、评估报告、失败案例、报告文件、发布、废弃、回滚、训练/终测入口可见；实际完成林纾包发布与一次版本回滚。
- **滚动条/弹窗滚动做了结构性修复并实测**：稳定滚动条槽、唯一弹窗正文滚动容器、固定头/底操作区、背景滚动锁可恢复。用户环境中“滚动条完全消失”的原始瞬时故障未能在无头 Chromium 中稳定复现，跨浏览器/真实操作系统外观仍标为未验证。
- 工作流状态“已发布”是工程发布动作；**不代表人工盲评通过或文学质量获独立评价**。林纾包此前完成等级仍为“试验风格包（同源代理）”，人工盲评待完成。

---

## 1. 材料分层与研究文章使用

### 1.1 分层原则

1. **作者原文层**：林纾 19 部核心译本、鲁迅作品 TXT、三个 EPUB 核心正文、朱生豪情书 14 卷等；用于文体统计、伪平行样本、规则回查、样例与索引。
2. **研究/导言层**：钱锺书《林纾的翻译》、郑振铎《林琴南先生》、马泰来《林纾翻译作品全目》，以及胡适卷/朱生豪卷编者导言；用于可选规范、评价标准、研究例句和版本说明。
3. **整理/出版层**：目录、版权页、出版说明、年表、编者注、OCR/校字记；只做来源与版本核验，不冒充正文风格证据。
4. **模型/工程推断层**：本轮代理归纳的规则、生成模式契约、前端状态判断、本地代理输出；与原文事实、研究观点分开标注。

研究文章中的原文/译文对读例句可作为“研究佐证”进入规则，但每条均标注研究者、篇名、章节、源文件行号和“研究文章引述”性质；本轮未重新取得外文原作逐句对齐时，不声称完成独立原文核验。钱锺书文中转引李贽、郑振铎文中转引沈雁冰等，均保留“研究者转引”层级；马泰来书目只用于版本/作者考订，不作为文体规则来源。

### 1.2 本轮实际使用的研究材料

| 模式/包 | 研究材料 | 处理结果 | 文件 |
|---|---|---|---|
| 林纾 | 钱锺书《林纾的翻译》（同册含郑振铎《林琴南先生》、马泰来《林纾翻译作品全目》） | 10 条研究指导规则，逐条引文+行号；钱、郑观点分歧保留 | `qinnan/research/layers/lin_shu.json`、`qinnan/research/RESEARCH_GUIDANCE.md` |
| 胡适 | 《胡适卷》导言（编者/研究性文字；具体作者署名需以版权页/文内署名复核） | 3 条可选规范：文白比例随时期/文类、白话普及、西洋文学方法 | `qinnan/research/layers/hu_shi.json` |
| 朱生豪译文 | 《朱生豪卷》前言（含转引罗新璋评价） | 3 条可选规范：流畅华赡/莎剧气派的评价层级、悲喜文类对照、版本修订分层 | `qinnan/research/layers/zhu_shenghao_translation.json` |
| 朱生豪情书 | EPUB 未提供独立研究论文 | 不虚构；仅 14 卷书信原文规则 | `qinnan/research/source_registry.json` |
| 鲁迅 | 工作区为 25 部作品 TXT，未提供独立研究论文 | 不虚构；仅原文统计与既有规则 | 同上 |

来源登记：`qinnan/research/source_registry.json`。可读手册：`qinnan/research/RESEARCH_GUIDANCE.md`。

### 1.3 林纾研究规则概览

完整字段（触发、动作、适用范围、不适用条件、反例、引文、行号、证据等级、是否允许正式生成）见 `research/layers/lin_shu.json` 与 `RESEARCH_GUIDANCE.md`。编号如下：

- `RR-LIN-01` 喜剧场面的渲染与谐谑加强（演述模式；钱锺书论《滑稽外史》“加油加酱”）。
- `RR-LIN-02` 以简短反应/插话平衡对话场面（“翁乃苦我”例）。
- `RR-LIN-03` 把抽象状态具象化为动作比喻（《拊掌录·睡洞》“力跃字沟”例）。
- `RR-LIN-04` 评点式引申议论与“外史氏曰”收束（《贼史》例；钱锺书指出作为翻译“不足为训”，但文章作法可启发心思，故仅限演述模式）。
- `RR-LIN-05` 戏剧不可默认小说化：对话/叙述比例与文类转换警示（郑振铎批评）。
- `RR-LIN-06` 删节/压缩必须显式授权并保留因果链（郑振铎论任意删节 + 钱锺书“删节原作”记述）。
- `RR-LIN-07` 弹性文言而非通篇古奥：容纳口语、隽语、外来词（钱锺书文体概括）。
- `RR-LIN-08` 对话引语标记的变化与省略（曰/对曰/问/答及省略条件）。
- `RR-LIN-09` 区分创造性“讹”与误译/OCR/排印错误（“爪立支”等缺陷不得模仿）。
- `RR-LIN-10` 口译—笔述合作模式支持两阶段流程（郑振铎记述林纾不谙外文、由合作者口述）。

其中 `RR-LIN-01/02/03/04/06` 的内容型增补/压缩默认只在 `lin_adaptive_retelling` 模式启用；忠实模式只启用表层文体、对话标记、文类警示、版本与来源类规则。

### 1.4 其他模式的研究层

- 胡适、朱生豪译文的导言/前言属于**可选增强**，不是训练强制前提；API：`GET /api/research?writer_key=hu_shi|zhu_shenghao_translation`。
- 鲁迅、朱生豪情书返回 `available:false` 与已登记来源状态；前端显示“无专题研究层，仅原文规则”，不会生成假研究观点。
- 通用研究原则（来源分层、研究者转引标注、冲突时原文优先、不得跨包搬运规则）适用于所有模式；见 `RESEARCH_GUIDANCE.md`。

---

## 2. 生成模式与内容边界

`app/translation/generation_modes.py` 实现三态契约；`app/translation/runtime.py` 在第二阶段按 `writer_key + generation_mode` 加载并过滤研究规则，把启用的研究指导文本注入提示词，同时在返回值中记录 `generation_mode`、`mode_contract`、`research_rule_ids`。

| 模式 | 默认/授权 | 允许 | 禁止/审计 |
|---|---|---|---|
| `faithful_translation` | 翻译家默认；林纾/朱译走“外文→普通中文→风格中文” | 句法、虚词、称谓、节奏、对话标记、文类/版本约束 | 不新增人物、关键事件、数字、因果、结局；内容型增补规则阻断 |
| `strict_faithful` | 用户要求严格忠实 | 更窄的表层风格转换 | 关闭比喻延展、插话、评点、压缩；记录阻断规则 |
| `lin_adaptive_retelling` | 仅林纾包；前端需确认显式启用 | 有限渲染、短反应/插话、比喻延展、评点式收束、有限压缩 | 不得新增关键人物/事件/因果；必须记录规则号、操作类型、来源、增补范围、事实保真检查 |

前端翻译页新增“生成模式”选择；选择“林译式演述/译写”时会弹确认。翻译任务 API 将 `generation_mode` 放入 `options` 并透传到 `style_transfer`。

**未完成项**：当前离线代理生成器仍以证据串替换为主，不具备真正的语义增补创作能力；研究模式的语义增补由本轮代理在验证集研究臂中实际撰写示范。生产使用应配置真实生成模型，并保留增补审计，不能把本地替换脚本称为“模型创作”。

---

## 3. 五臂验证评估与失败案例

### 3.1 新的研究校准 run

- Run ID：`eval_linres_20261121021103`
- 范围：**仅林纾验证集 6 例**（均来自《拊掌录·李迫大梦》片段）；类型 `validation_research`。
- 报告：`qinnan/research/evaluations/lin-five-arm-validation.md` / `.json`。
- 页面：风格包详情 → “评估报告、终测与失败案例” → `validation_research/val` → “查看报告/案例”；弹窗显示 6 案例 × 5 臂 = 30 个输出。
- 该 run 是冻结包外的研究层校准；**没有重跑最终测试**，原终测 run `eval_11b6426e37c44af8a3603f0a4a2543be` 保持一次有效记录。

### 3.2 五臂自动指标（同源自测）

| 臂 | 模型/生成方式 | 均分 | 字级 bigram F1 | 内容保真 | 长度比 |
|---|---|---:|---:|---:|---:|
| plain | 本地中性化输入 | 85.917 | 0.878 | 1.0 | 1.000 |
| bare | 本地裸模仿代理 | 85.602 | 0.881 | 1.0 | 0.991 |
| generic | 本地通用文言/风格代理 | 96.172 | 0.958 | 1.0 | 0.994 |
| pack（原文规则） | 本地证据替换代理 | 94.937 | 0.938 | 1.0 | 0.991 |
| research（研究规范） | **本轮当前代理实际撰写** + 研究规则审计 | 91.722 | 0.757 | 1.0 | 1.122 |

解释：研究臂因加入评点句、短反应、比喻延展和缺失标记，长度增加约 12.2%，与参考译文的字级重合下降；内容保真自动检查仍为 1.0。**不能据此声称研究层提高了风格辨识度**；它证明研究规则可被显式执行并留下审计，文学效果仍需人工盲评/独立模型评价。通用文言臂自动分最高，也说明字级重合类指标不足以区分“林纾风格”和“通用文言腔”。

### 3.3 必须展示的失败案例

1. **案例 4：输入截断**。原文输入在“我无”处中断；研究臂保留残字并加 `〔输入片段至此中断；缺字不补〕`，不能验证完整篇章。
2. **案例 6：OCR/早期白话疑难点“不你”**。研究臂标记 `〔存疑，不擅改〕`；旧 pack 臂机械替换成“弗汝”，存在把疑难点误当规则命中的风险。
3. **案例 1/2/5：评点式增补边界**。研究臂新增“外史氏曰”等收束句，属于演述模式操作；若用于严格忠实翻译或被当成原文事实，会越界。需人工判断是否“增而有据、评不混事”。
4. **机械替换/通用文言无法区分**：此前林纾终测中 pack 与 generic 均分差仅 +0.04，且 6/6 案例被标风险；详见包内 `evaluation/final-test-report.md` 与 `/mnt/tos/workspace/reports/lin-shu-pretraining-20261120-final.md`。
5. **基线污染（已记录的代码缺陷）**：`app/translation/runtime.py` 的 bare 分支曾让胡适、朱生豪译文、情书包共用 `direct_lu_xun_imitation`（鲁迅标记词表）。本轮未重跑已锁终测；后续新版本必须改为各包独立的无包基线或真实裸模型。
6. **报告可读性**：长 Markdown/JSON 报告现通过 `/api/packs/{id}/file-content` 读取并在独立滚动正文区显示；实测 `evaluation/final-test-report.md` 可打开约 49,404 字符内容。

---

## 4. 风格包入口问题：根因、修复与实测

### 4.1 根因

- 后端 `GET /api/packs` 实际会返回全部 21 个包，但旧前端“风格包”页只提供简单表格、详情弹窗仅拉取 pack + rules；**评估 run、失败案例、包内报告文件、任务状态/终测锁定状态没有聚合到包详情**。
- 冻结、终测、校准、发布能力分散在“语料训练”任务详情和“评估”页；包列表只有通用“发布/回滚”按钮，未按 `draft / failed / awaiting_confirmation / test_locked / published / deprecated / imported` 状态给出下一步，导致“有包但不知道能否评估/发布”。
- 历史包、导入包、同包键多版本共用 `pack_key`，但 `job_id`、`status`、`manifest.evaluation`、`test_locked` 的映射没有在包详情中解释；发布操作直接改 pack 状态，和训练任务工作流存在双状态源。

### 4.2 修复内容

- 后端 `GET /api/packs/{pack_id}` 聚合：`job`（任务状态、test_locked、current_pack）、`evaluation_runs`（类型、案例数、失败数、pack 均分）、`report_files`。
- 新增 `GET /api/packs/{pack_id}/file-content?path=...`：限制 `.md/.json/.txt/.jsonl/.csv`、4MB、路径必须留在包根目录内（穿越返回 400/404）。
- 前端 `renderPacks()` 重写：作家/状态筛选、来源 job、版本/包 ID、规则/样例数、评估徽标、状态化下一步、行内“详情/报告、发布、冻结/终测、恢复训练、导出”。
- 包详情弹窗新增：评估报告与失败案例表、报告文件按钮、研究规范层、规则摘要、版本/发布/回滚表、底部操作区。
- `showEvalRunModal()` 渲染 6 案例 × N 臂输出、指标、检索规则/样例与错误；`viewPackFile()` 打开长报告。
- 发布/废弃/回滚：`publishPack()`、`deprecatePack()`、`rollbackToPack()` 调 `/api/packs/{id}/status`；同包键发布新版本时后端自动把旧 published 版本转 deprecated。`openTrainingFromPack()` 跳回训练任务详情处理冻结/终测/重试。

### 4.3 实际验证（Chromium 146 headless + CDP）

- 页面加载后风格包表格 **21 行**，覆盖林纾、鲁迅、胡适、朱生豪译文、朱生豪情书。
- 依次打开 5 位作家最新包详情成功；林纾详情显示 **10 条研究规则**、6 个报告文件、3 个评估 run（新增五臂 run 后为 4 个）。
- 评估弹窗实测：`eval_linres_20261121021103` 显示 **6 案例、30 个输出（5 臂）**，research 臂 6 个。
- 报告文件实测：`evaluation/final-test-report.md` 读取长度 **49,404 字符**。
- 发布闭环：先通过页面 `publishPack` 发布导入版林纾包 `pack_9bce3bb...`；随后通过“回滚/发布此版”发布原冻结包 `pack_f634c554...`，导入包自动变为 `deprecated`。最终 DB 状态：
  - `pack_f634c5540f234e7f9b3b6e38fb5ad9d7 = published`
  - `pack_9bce3bbacf434e39b5dfc0cfbebccec0 = deprecated`
- 发布是工作流验证；不代表研究层/文学质量已通过人工盲评。
- 自动化测试：`tests.test_qinnan` **18/18 OK**；新增 `tests.test_research_api` **4/4 OK**。日志：`qinnan/data/tests-qinnan-20261121-final.log`、`qinnan/data/tests-research-api-20261121-final.log`。
- 证据 JSON/截图：`qinnan/research/ui_e2e.mjs`、`ui_targeted.mjs`、`ui_final_smoke.mjs`、`data/ui-e2e-result.json`、`data/ui-targeted-result.json`、`data/ui-final-smoke.json`、`data/ui-shots/01..13*.png`、`research/VERIFICATION_SUMMARY.json`。

---

## 5. 滚动条问题：根因、修复与实测边界

### 5.1 代码审计发现的风险（未把猜测说成已完全复现）

- 旧 `.modal-backdrop` 用 grid 居中，`.modal` 自身 `max-height:90vh; overflow:auto`；长报告、宽表和嵌套 `.scroll` 容器同时承担滚动，存在滚动职责竞争。
- 旧代码没有统一的背景滚动锁；异步轮询会重渲染训练详情，弹窗内容可被替换，滚动状态和焦点容易不一致。
- 底部 `.modal-actions` 使用 sticky/floating 样式时会浮在正文上；在小窗口中可能遮挡文本首行和操作区。
- `scrollbar-gutter` 未稳定预留，内容高度变化（表格/报告加载、Tab 切换）时右侧滚动条槽可能出现/消失。

### 5.2 修复

- `html { overflow-y: scroll; scrollbar-gutter: stable; }`，稳定右侧滚动条槽。
- 弹窗改为 flex shell：`.modal-header` 固定、`.modal-body` 独立滚动、`.modal-footer` 固定在弹窗外层底部；`.modal-actions` 被移动到 footer，不再悬浮遮挡正文。
- 打开弹窗时锁定背景根滚动（`overflowY=hidden`），关闭/Esc/点遮罩恢复内联值并恢复原 `scrollY`；`selectTab` 跳转训练页前先关闭弹窗。
- 宽表使用 `.pack-table-wrap` 内部滚动并保持 `min-width:0`；小窗口（≤700px）调整 padding、筛选器和操作按钮布局；主要按钮均为原生 `button/a`，可 Tab 聚焦（实测 `tabIndex=0`）。

### 5.3 实测结果

- 1440×900 与 1280×600 视口：页面 `scrollHeight=942 > 600`，可滚动到底；滚动条宽度 `15px`，`scrollbar-gutter=stable`。
- 弹窗打开时：`documentElement overflowY=hidden`，背景不再产生第二条滚动条；`.modal-body` 为唯一正文滚动区，footer 在滚动区外。
- 连续 3 次打开/关闭：`open=true / closed=true`；关闭后 `overflowY=scroll`、`modalHidden=true`；`packs → evaluation → packs` 切换后表格仍为 21 行且无残留弹窗。
- 键盘焦点：详情按钮 `BUTTON`、`tabIndex=0`。
- **未验证**：用户真实浏览器（尤其 Windows 经典滚动条、macOS 覆盖滚动条、Firefox/Safari）、浏览器缩放的所有档位、以及“滚动条间歇完全消失”的原始时序。本轮在无头 Chromium 146 中稳定复现并修复的是滚动容器竞争/操作栏遮挡/滚动锁缺失，不等同于覆盖所有 OS 滚动条外观问题。

---

## 6. 尚未解决 / 下一轮优先项

1. **真实生成与独立评价缺失**：未配置外部模型；研究臂由当前代理撰写，四基线为本地规则代理。应接入真实生成/评价模型，重跑独立评价与人工盲评，不得把同源自测分数当文学质量证明。
2. **研究层尚未进入不可变 rc1 包运行时文件**：当前通过 `research/layers` API 与 `runtime.py` 动态注入；五臂 run 是验证集校准记录。若要发布研究增强版，应创建新包版本、新训练/验证/测试划分，不能复用已锁终测成绩。
3. **终测不可重跑**：本轮没有重跑最终测试；所有研究规则调整均在验证集/审计层。后续需要新的独立测试集或明确标注测试复用限制。
4. **基线污染与跨包重复仍需数据层清理**：bare 分支误用鲁迅词表需在新版本修复；上一轮发现的朱生豪译文卷篇首书信段与情书包第 261 封近重复，仍应从译文正文/样例/规则证据中隔离。
5. **导言署名需版本核验**：胡适卷/朱生豪卷前言的具体作者与转引层级已谨慎标注，但正式发布前应核对版权页、目录署名和原书页码。
6. **UI 冻结/终测按钮未对已锁任务重复点击**：相关 API 与任务详情入口已存在；本轮实际完成的是包详情、报告查看、发布、废弃、回滚闭环。对 draft/failed 任务的“启动/恢复训练”只验证了入口与既有测试，未在本轮重跑长流水线。

---

## 7. 关键文件索引

- 总报告（本文件）：`/mnt/tos/workspace/reports/style-model-reconstruction-ui-fix-20261121.md`
- 研究手册：`qinnan/research/RESEARCH_GUIDANCE.md`
- 林纾研究层：`qinnan/research/layers/lin_shu.json`
- 胡适/朱译可选层：`qinnan/research/layers/hu_shi.json`、`zhu_shenghao_translation.json`
- 来源登记：`qinnan/research/source_registry.json`
- 五臂评估：`qinnan/research/evaluations/lin-five-arm-validation.md` / `.json`
- 验证汇总：`qinnan/research/VERIFICATION_SUMMARY.json`
- 前端：`qinnan/app/web/app.js`、`qinnan/app/web/styles.css`
- 后端：`qinnan/app/api/research_routes.py`、`qinnan/app/api/pack_routes.py`、`qinnan/app/translation/generation_modes.py`、`qinnan/app/translation/runtime.py`
- 测试：`qinnan/tests/test_research_api.py`、`qinnan/data/tests-qinnan-20261121-final.log`
- 截图：`qinnan/data/ui-shots/`
