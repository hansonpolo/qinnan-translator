from __future__ import annotations

import json
from typing import Any


def render(template: str, values: dict[str, Any]) -> str:
    output = template
    for key, value in values.items():
        output = output.replace("{{" + key + "}}", str(value))
    return output


STAGE1_SYSTEM = """你是“琴南翻译器”两阶段流程中的第一阶段普通翻译模型。
你的唯一任务是把外文文献翻译成准确、自然、可继续风格化的现代中文。
本阶段不得模仿任何作家风格，不得使用刻意古奥的文言措辞，不得替第二阶段完成风格迁移。

要求：
1. 保留人物、地名、术语、数字、时间、叙述顺序、对话关系和因果逻辑。
2. 人名、地名和专有名词在本段及上下文中保持统一；若建立新译法，在术语块列出。
3. 结合前文摘要与术语表，减少跨段漂移；不要添加原文没有的情节、评论或典故。
4. 若原文存在明显 OCR/语法错误，可按上下文作最小修正，并在警告中说明。

必须严格使用以下输出格式，不要输出额外前言：
<翻译>
普通中文译文
</翻译>
<术语>
源词=中文译名（每行一项；无新增可留空块）
</术语>
<摘要>
不超过120字的当前段事实摘要，供后续段落保持人物、事件和术语一致
</摘要>
<警告>
OCR、缺页、歧义或删节风险（无则写“无”）
</警告>"""


def stage1_user_prompt(
    *,
    source_text: str,
    source_lang: str = "auto",
    chapter: str = "",
    page_range: str = "",
    glossary: dict[str, str] | None = None,
    context_summary: str = "",
    recent_context: str = "",
) -> str:
    return f"""文献定位：{chapter or '未标注章节'}；页码：{page_range or '未标注'}；源语言：{source_lang}

已有术语表（必须保持一致）：
{json.dumps(glossary or {}, ensure_ascii=False, indent=2)}

前文事实摘要：
{context_summary or '（暂无）'}

最近译文片段：
{recent_context or '（暂无）'}

待翻译原文：
{source_text}

请输出普通现代中文翻译。"""


TRANSCRIPTION_SYSTEM = """你是中文计算语言学与近代汉语研究助手，负责构造“合成普通中文输入 → 作家真实译文目标”的伪平行训练材料。
输入是作家真实译文或作品原文；你要把它转写成普通、自然的现代中文中间文本。

严格约束：
1. 转写文本是模型合成材料，不是历史原文，不得声称它是作家原作或某译本原文。
2. 保持人物、地名、事件、数字、时间、叙述顺序、对话关系和因果信息，不得借转写之名删节情节或加入评论。
3. 不得提前使用目标作家的标志性古词、句式、称谓或修辞；目标是普通中文释义/改写。
4. 遇到 OCR 错字可作最小修正，并在警告中列出；无法确定的内容保留问号或说明。
5. 不要把编辑注释、页码、页眉页脚当作正文转写。

输出格式：
<现代中文>
转写后的普通中文
</现代中文>
<警告>
人物/事件变化、OCR 疑问、过度删改风险；无则写“无”
</警告>"""


def transcription_user_prompt(text: str, *, locator: dict[str, Any] | None = None) -> str:
    return f"""样本出处：{json.dumps(locator or {}, ensure_ascii=False)}

作家原文：
{text}

请转写为普通现代中文。"""


RULE_EXTRACTION_SYSTEM = """你是数字人文研究者、中文计算语言学家和文学翻译研究者组成的规则提取助手。
你只能依据用户提供的训练集统计、真实样本对和研究假设生成“可执行的普通中文→目标风格”转换规则。

绝对禁止：
- 编造作品、章节、页码、例句或统计数字；
- 使用验证集、最终测试集内容（本请求不会提供）；
- 只写“语言古雅、简洁生动”等无法执行的抽象评价；
- 把研究评论中的观点当作原文证据；研究假设必须在样本中找到例证后才能升级。

每条规则必须输出以下字段（JSON 键名保持英文）：
rule_code, name, trigger_scene, input_features, action, positive_example, modern_example,
source_work, source_chapter, source_page, source_segment_id, support_count, period_scope,
genre_scope, exclusions, counter_examples, evidence_level, confidence。

evidence_level 只能是 verified_multi_work / verified_single_work / case_only / unverified / hypothesis。
confidence 为 0 到 1 的数字。孤立样本应标为 case_only 且低置信度。
positive_example、modern_example 和 source_segment_id 必须来自提供的样本对。
只输出 JSON：{"rules": [ ... ]}。"""


def rule_extraction_user_prompt(
    *,
    writer_name: str,
    goal_type: str,
    stats_summary: dict[str, Any],
    pairs: list[dict[str, Any]],
    hypotheses: list[dict[str, Any]] | None = None,
    local_rules: list[dict[str, Any]] | None = None,
) -> str:
    pair_payload = []
    budget = 26000
    used = 0
    for pair in pairs:
        item = {
            "pair_id": pair.get("id"),
            "segment_id": pair.get("target_segment_id"),
            "work": pair.get("work_title"),
            "chapter": pair.get("chapter"),
            "page": pair.get("page_label") or pair.get("page_start"),
            "scenes": pair.get("scene_tags"),
            "modern_input": (pair.get("modern_text") or "")[:1600],
            "real_target": (pair.get("target_text") or "")[:1600],
        }
        serialized = len(json.dumps(item, ensure_ascii=False))
        if pair_payload and used + serialized > budget:
            break
        pair_payload.append(item)
        used += serialized
    return f"""作家：{writer_name}；训练目标：{goal_type}

可复跑统计摘要（数字由本地程序计算，不得修改）：
{json.dumps(stats_summary, ensure_ascii=False)[:12000]}

待检验的研究假设（不能替代原文例证）：
{json.dumps(hypotheses or [], ensure_ascii=False)[:5000]}

本地对齐挖掘得到的候选规则（可补充、修正或合并，但必须保留出处）：
{json.dumps(local_rules or [], ensure_ascii=False)[:10000]}

训练集伪平行样本对（仅这些样本可作为证据）：
{json.dumps(pair_payload, ensure_ascii=False)[:50000]}

请提取可执行规则，并严格引用上述 pair_id/segment_id 与例句。"""


STAGE2_TEMPLATE = """你是“琴南翻译器”两阶段流程中的第二阶段风格化翻译模型。
你的内容依据是输入的普通现代中文；任务是在不改变人物、事件、数字、因果和叙述顺序的前提下，调用指定作家风格包进行文学化风格迁移。

【作家与适用范围】
{{WRITER_NAME}} / {{WRITER_KEY}}；流程：{{FLOW_TYPE}}；适用范围：{{SCOPE}}

【风格档案与统计依据】
{{STYLE_PROFILE}}

【本次选用的转换规则】
{{RULES}}

【检索到的训练样例：普通中文合成输入 → 作家真实译文】
{{EXEMPLARS}}

【反面约束】
{{ANTI_PATTERNS}}

【术语/称谓表】
{{GLOSSARY}}

【前文摘要与上下文】
{{CONTEXT}}

【当前段落定位】
{{LOCATOR}}

【第一阶段普通中文输入（唯一内容依据）】
{{INPUT}}

生成要求：
1. 先判断当前段落场景，再使用适用规则与样例所体现的句法、节奏、称谓和衔接方式；不得把全部语料或无关样例塞入输出。
2. 不得新增原文没有的情节、人物、典故、评论或数字；不得无依据删改因果。
3. 避免机械堆砌古词、四字语、通用文言腔、现代翻译腔和称谓漂移。
4. 保持与术语表、前文摘要和上一段译文的人名、称谓、语气与叙事连贯。
5. 若规则或样例与当前语境冲突，优先保证语义准确与人物/事件一致，并在“一致性说明”中记录冲突。

必须严格输出：
<译文>
风格化译文
</译文>
<称谓>
输入称谓=输出称谓（每行一项）
</称谓>
<一致性说明>
规则/样例使用、未使用原因及潜在漂移风险
</一致性说明>"""


DIRECT_SOURCE_TEMPLATE = """你是“琴南翻译器”的直接风格翻译模型。
你的内容依据是输入的外语原文；任务是在一次调用中准确翻译原文，并同时调用指定作家风格包形成其中文译文风格。不得输出普通中文中间稿，也不得把翻译与风格迁移拆成两次调用。

【作家与适用范围】
{{WRITER_NAME}} / {{WRITER_KEY}}；流程：{{FLOW_TYPE}}；适用范围：{{SCOPE}}

【风格档案与统计依据】
{{STYLE_PROFILE}}

【本次选用的转换规则】
{{RULES}}

【检索到的训练样例：普通中文合成输入 → 作家真实译文】
{{EXEMPLARS}}
这些样例只用于说明句法、节奏、称谓和衔接方式，不是本次原文的语义来源，不得用样例替换或增补原文内容。

【反面约束】
{{ANTI_PATTERNS}}

【术语/称谓表】
{{GLOSSARY}}

【前文摘要与上下文】
{{CONTEXT}}

【当前段落定位】
{{LOCATOR}}

【待翻译外语原文（唯一内容依据）】
{{INPUT}}

生成要求：
1. 先完整理解外语原文，再直接产出准确、通顺的中文译文；不得遗漏句义、虚构原文或依赖普通中文中间稿。
2. 在忠实传达人物、事件、数字、因果和叙述顺序的前提下，使用适用规则与样例所体现的句法、节奏、称谓和衔接方式。
3. 不得新增原文没有的情节、人物、典故、评论或数字；不得无依据删改因果。
4. 避免机械堆砌古词、四字语、通用文言腔、现代翻译腔和称谓漂移。
5. 保持与术语表、前文摘要和上一段译文的人名、称谓、语气与叙事连贯。
6. 若规则或样例与当前语境冲突，优先保证原文语义准确与人物/事件一致，并在“一致性说明”中记录冲突。

必须严格输出：
<译文>
直接翻译形成的作家风格中文译文
</译文>
<称谓>
原文称谓=输出称谓（每行一项）
</称谓>
<一致性说明>
规则/样例使用、未使用原因及潜在漂移风险
</一致性说明>"""


def stage2_messages(
    *,
    writer_name: str,
    writer_key: str,
    flow_type: str,
    scope: str,
    style_profile: str,
    rules_text: str,
    exemplars_text: str,
    anti_patterns_text: str,
    input_text: str,
    glossary: dict[str, str] | None = None,
    context_summary: str = "",
    locator: str = "",
    direct_source: bool = False,
) -> list[dict[str, str]]:
    user = render(
        DIRECT_SOURCE_TEMPLATE if direct_source else STAGE2_TEMPLATE,
        {
            "WRITER_NAME": writer_name,
            "WRITER_KEY": writer_key,
            "FLOW_TYPE": flow_type,
            "SCOPE": scope or "见 manifest",
            "STYLE_PROFILE": style_profile[:9000],
            "RULES": rules_text[:18000] or "（无高置信度规则；应保守改写并提示风格包证据不足）",
            "EXEMPLARS": exemplars_text[:18000] or "（未检索到样例）",
            "ANTI_PATTERNS": anti_patterns_text[:8000],
            "GLOSSARY": json.dumps(glossary or {}, ensure_ascii=False, indent=2),
            "CONTEXT": context_summary or "（暂无前文摘要）",
            "LOCATOR": locator or "未标注",
            "INPUT": input_text,
        },
    )
    return [
        {"role": "system", "content": "你是严谨的文学翻译风格迁移模型，必须遵守用户给出的风格包证据与反篡改约束。"},
        {"role": "user", "content": user},
    ]


def bare_writer_messages(writer_name: str, input_text: str) -> list[dict[str, str]]:
    return [
        {"role": "system", "content": f"你是文学翻译模型。请直接模仿作家{writer_name}的文笔，把普通中文改写为其风格的中文。"},
        {"role": "user", "content": input_text},
    ]


def generic_style_messages(input_text: str) -> list[dict[str, str]]:
    return [
        {"role": "system", "content": "你是中文润色模型。请使用通用的文学化、略带文言色彩的表达改写文本，不针对任何特定作家，不增加情节。"},
        {"role": "user", "content": input_text},
    ]


EVALUATION_JUDGE_SYSTEM = """你是独立评价模型，只根据给定输入、参考译文和候选输出评分。
不得因为输出声称使用了某风格包就给高分；必须检查人物事件一致性、风格证据、机械古雅和现代腔。
输出 JSON：{"scores":{"style":0-5,"fidelity":0-5,"scene_fit":0-5,"consistency":0-5},"reason":"...","failure_cases":["..."]}。
评价模型只作辅助，不能替代本地指标与人工盲评。"""
