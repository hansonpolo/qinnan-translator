import json, pathlib, datetime
RD=pathlib.Path('/mnt/tos/workspace/qinnan/research')
layers_dir=RD/'layers'
out=['# 研究规范层与生成模式约束（2026-11-21）','',f'生成时间：{datetime.datetime.now().isoformat(timespec="seconds")}','',
'## 材料分层原则','',
'1. **作者原文层**：19 部林译小说、鲁迅作品 TXT、三个 EPUB 的核心正文、朱生豪情书批次等；用于统计、样例、规则回查。',
'2. **研究/导言层**：钱锺书《林纾的翻译》、郑振铎《林琴南先生》、马泰来《林纾翻译作品全目》，以及胡适卷/朱生豪卷编者导言；用于可选规范、评价标准和研究例句。',
'3. **整理/出版层**：目录、版权页、出版说明、年表、编者注、OCR 说明；只用于版本与来源核验，不进入风格规则证据。',
'4. **模型推断层**：本轮代理对规则的归纳、生成模式契约和前端状态判断；与原文事实、研究观点分开标注。','',
'研究文章中的原文/译文对读例句可直接作为“研究佐证”，但出处标为研究文章；本轮未重新找到外文原作逐句核对时，不冒充独立原文核验。研究者转引他人（如钱锺书文中引李贽，朱生豪前言转引罗新璋）保留转引层级。','',
'## 其他作家/译者模式','',
'- **胡适包**：已从《胡适卷》导言抽取 3 条可选规范（文白比例随时期/文类变化、白话普及、西洋文学方法）。导言作者署名需以版权页/文内署名复核，不强行归属到具体学者个人。',
'- **朱生豪译文包**：已从《朱生豪卷》前言抽取 3 条可选规范（流畅华赡/莎剧气派的研究评价、悲喜文类对照、版本修订分层）。该包无外文原文，不做忠实度/BLEU 结论；不得借用情书包规则。',
'- **朱生豪情书包**：EPUB 未提供独立研究论文；仅使用 14 卷书信原文规则。研究层不是强制前提。',
'- **鲁迅包**：工作区为 25 部作品 TXT，未提供独立研究论文；仅使用原文统计与规则。不得把林纾/胡适/朱生豪规则复制为鲁迅规则。','',
'## 生成模式契约','',
'| 模式 | 适用 | 允许的文体调整 | 增补/评点/压缩 | 审计 |','|---|---|---|---|---|',
'| `faithful_translation` | 翻译家默认；林纾/朱译两阶段第二阶段 | 句法、虚词、称谓、节奏、对话标记等有证据的调整 | 不做实质性新增人物/事件/因果；研究层中仅表层/文类/版本规则可启用 | 记录命中规则 |',
'| `strict_faithful` | 用户要求严格忠实 | 更窄的表层风格转换 | 关闭比喻延展、插话、评点收束、压缩等内容型操作 | 记录被阻断规则 |',
'| `lin_adaptive_retelling` | 仅林纾包，用户显式选择 | 可使用 RR-LIN-01～04、06 等演述规则 | 允许有限渲染、短反应/插话、比喻延展、评点式收束、有限压缩；不得新增关键人物/事件/数字/因果/结局 | 必须记录规则号、增补类型、来源、事实保真检查 |','',
'林译式增补的边界来自钱锺书所举《滑稽外史》《拊掌录·睡洞》《贼史》等研究例句；这些是**有研究佐证的局部译写策略**，不是任意编造权。研究规范与林译原文统计冲突时，以可复核的林译原文为准；钱锺书与郑振铎的分歧（如删节原因、文类误置评价）保留，不强行统一。','']
for key in ['lin_shu','hu_shi','zhu_shenghao_translation']:
 p=layers_dir/f'{key}.json'
 if not p.exists(): continue
 d=json.loads(p.read_text())
 out += [f"## {d.get('writer_name')}：{d.get('layer_id')}（{d.get('rule_count')} 条）",'',f"来源：{d.get('primary_research_article')}",'']
 for r in d.get('rules',[]):
  src=r.get('source') or {}
  out += [f"### {r['rule_id']} {r['name']}",'',
   f"- 层级：`{r.get('layer')}` / `{r.get('kind')}`；证据等级：{r.get('evidence_level')}；默认模式：`{r.get('default_enabled_in')}`；置信度 {r.get('confidence')}",
   f"- 来源：{src.get('researcher','')}《{src.get('article','')}》{src.get('article_section','')}（{src.get('source_file','')}）",
   f"- 触发：{r.get('trigger')}", f"- 动作：{r.get('action')}", f"- 适用范围：{r.get('scope')}", f"- 不适用/反例：{r.get('do_not_apply')} {r.get('counterexample','')}",
   '- 研究例句：']
  for q in r.get('evidence_quotes',[]):
   out.append(f"  > {q.get('quote')}  \n  > — {q.get('source_file')}:{q.get('line_start')}（{q.get('source_type')}）")
  out.append('')
(RD/'RESEARCH_GUIDANCE.md').write_text('\n'.join(out),encoding='utf-8')
print('wrote',RD/'RESEARCH_GUIDANCE.md', len('\n'.join(out)))
