from __future__ import annotations

import difflib
from typing import Any

from ..analysis.features import split_sentences
from ..analysis.mining import page_label, scene_list


def seed_hypotheses(writer_key: str, writer_name: str) -> list[dict[str, Any]]:
    if writer_key != "lin_shu" and writer_name != "林纾":
        return []
    source = "钱锺书《林纾的翻译》中的研究观点（评论来源；需在林译语料中验证，不能替代原文例证）"
    rows = [
        {
            "rule_code": "HYP-LIN-01",
            "name": "研究假设：叙述压缩与可能的删节",
            "trigger_scene": "叙述/景物/议论",
            "input_features": "普通中文较冗长或信息重复时，检查目标样本是否压缩表达。",
            "action": "先作为待验证假设；只有在样本对中反复观察到可执行的压缩/合并操作后，才生成转换规则。伪平行语料不能单独证明相对外文原作的删节。",
            "exclusions": "不得据此规则删除人物、事件、数字或因果；外文原作对齐语料缺失时，不声称证明了翻译删节。",
        },
        {
            "rule_code": "HYP-LIN-02",
            "name": "研究假设：幽默、抒情与景物处的增饰",
            "trigger_scene": "幽默/抒情/景物",
            "input_features": "场景标签为幽默、抒情或景物，且目标文本出现语气、比喻或节奏性扩展。",
            "action": "检查对齐样本中的增补成分是否为语气、衔接或修辞性扩展；不得把新增情节合理化。",
            "exclusions": "若无外文原文或可靠对齐，不能判断增饰是译者创造、口译者贡献还是底本差异。",
        },
        {
            "rule_code": "HYP-LIN-03",
            "name": "研究假设：句读接榫与句法松紧",
            "trigger_scene": "叙述/对话",
            "input_features": "长句、连接词、指代转换和段落过渡。",
            "action": "用句长分布、标点密度、连接成分和跨句例证检查“接榫/过脉”方式，再形成可执行的句读重组规则。",
            "exclusions": "不得把所有长句都视为缺陷或统一改短；需区分作品、时期和场景。",
        },
        {
            "rule_code": "HYP-LIN-04",
            "name": "研究假设：文白夹杂与外来事物/称谓处理",
            "trigger_scene": "称谓/器物/地名/对话",
            "input_features": "外来人名地名、器物、身份称谓、音译词与文言句法共现。",
            "action": "从语料中提取称谓、音译形式和上下文处理方式，形成一致性与本土化规则；避免现代译名倒灌。",
            "exclusions": "不得用现代标准译名自动替换林译译名，除非用户明确要求。",
        },
        {
            "rule_code": "HYP-LIN-05",
            "name": "研究假设：对话口吻与叙述者介入",
            "trigger_scene": "对话/议论",
            "input_features": "引号、说话动词、感叹、问答、叙述者评论。",
            "action": "检查话轮、语气词、称谓以及叙述者议论介入的位置；规则必须保留对话信息与说话人关系。",
            "exclusions": "不得把叙述者评论无依据地插入所有段落。",
        },
        {
            "rule_code": "HYP-LIN-06",
            "name": "研究假设：时期与原作类型造成风格差异",
            "trigger_scene": "全部",
            "input_features": "不同作品、时期、文类和原作国别。",
            "action": "按作品/时期/文类建立子档案；元数据不足时标为未知，不强行分期或平均为单一风格。",
            "exclusions": "样本仅来自一部作品或一个时期时，不得声称适用于全部林译小说。",
        },
    ]
    result = []
    for row in rows:
        result.append(
            {
                **row,
                "positive_example": "",
                "modern_example": "",
                "source_work": "研究评论（非语料证据）",
                "source_chapter": "",
                "source_page": "",
                "source_segment_id": "",
                "support_count": 0,
                "distinct_works": 0,
                "period_scope": "待分期",
                "genre_scope": "待分类",
                "counter_examples": "[]",
                "evidence_level": "hypothesis",
                "confidence": 0.1,
                "status": "hypothesis",
                "extraction_method": "research_hypothesis",
                "evidence": {"commentary_source": source, "verified_in_corpus": False},
            }
        )
    return result


def _pair_lengths(pair: dict[str, Any]) -> tuple[int, int]:
    modern = len("".join(split_sentences(pair.get("modern_text") or "")))
    target = len("".join(split_sentences(pair.get("target_text") or "")))
    return modern, target


def verify_hypotheses(
    hypotheses: list[dict[str, Any]],
    pairs: list[dict[str, Any]],
    stats: dict[str, Any],
) -> list[dict[str, Any]]:
    if not hypotheses:
        return []
    sample_pairs = pairs[:80]
    ratios = []
    delete_examples = []
    insert_examples = []
    long_sentence_examples = []
    dialogue_examples = []
    appellation_examples = []

    for pair in sample_pairs:
        modern = pair.get("modern_text") or ""
        target = pair.get("target_text") or ""
        if not modern or not target:
            continue
        modern_len, target_len = _pair_lengths(pair)
        if modern_len > 30 and target_len > 30:
            ratios.append(target_len / modern_len)
        matcher = difflib.SequenceMatcher(None, modern, target, autojunk=False)
        deletes = 0
        inserts = 0
        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if tag in {"delete", "replace"} and i2 - i1 >= 6:
                deletes += 1
                if len(delete_examples) < 5:
                    delete_examples.append(
                        {
                            "pair_id": pair.get("id"),
                            "segment_id": pair.get("target_segment_id"),
                            "work": pair.get("work_title"),
                            "page": page_label(pair),
                            "modern_context": modern[max(0, i1 - 25) : min(len(modern), i2 + 35)],
                            "target_context": target[max(0, j1 - 25) : min(len(target), j2 + 35)],
                        }
                    )
            if tag in {"insert", "replace"} and j2 - j1 >= 4:
                inserts += 1
                if len(insert_examples) < 5:
                    insert_examples.append(
                        {
                            "pair_id": pair.get("id"),
                            "segment_id": pair.get("target_segment_id"),
                            "work": pair.get("work_title"),
                            "page": page_label(pair),
                            "modern_context": modern[max(0, i1 - 25) : min(len(modern), i2 + 35)],
                            "target_context": target[max(0, j1 - 25) : min(len(target), j2 + 35)],
                        }
                    )
        if "对话" in scene_list(pair.get("scene_tags")) or "“" in target:
            if len(dialogue_examples) < 5:
                dialogue_examples.append(
                    {
                        "pair_id": pair.get("id"),
                        "segment_id": pair.get("target_segment_id"),
                        "work": pair.get("work_title"),
                        "page": page_label(pair),
                        "modern_context": modern[:260],
                        "target_context": target[:260],
                    }
                )
        if len(target) > 350 and len(long_sentence_examples) < 5:
            sentences = split_sentences(target)
            longest = max(sentences, key=len, default="")
            if len(longest) > 80:
                long_sentence_examples.append(
                    {
                        "pair_id": pair.get("id"),
                        "segment_id": pair.get("target_segment_id"),
                        "work": pair.get("work_title"),
                        "page": page_label(pair),
                        "target_context": longest[:360],
                    }
                )
        appellations = [item.get("term") for item in (stats.get("appellations") or [])[:10]]
        if appellations and any(term in target for term in appellations):
            if len(appellation_examples) < 5:
                appellation_examples.append(
                    {
                        "pair_id": pair.get("id"),
                        "segment_id": pair.get("target_segment_id"),
                        "work": pair.get("work_title"),
                        "page": page_label(pair),
                        "target_context": target[:300],
                        "terms": [term for term in appellations if term in target][:5],
                    }
                )

    median_ratio = sorted(ratios)[len(ratios) // 2] if ratios else None
    work_count = len(stats.get("work_distribution") or {})
    checks = {
        "HYP-LIN-01": {
            "median_target_modern_length_ratio": round(median_ratio, 3) if median_ratio else None,
            "long_delete_operations_sampled": len(delete_examples),
            "examples": delete_examples,
            "interpretation": "仅检验同一内容的中文表达压缩/合并；相对外文原作的实际删节需可靠中外对齐语料。",
        },
        "HYP-LIN-02": {
            "long_insert_operations_sampled": len(insert_examples),
            "examples": insert_examples,
            "interpretation": "对齐插入片段可显示语气、连接或修辞扩展；不能单独证明情节性增饰。",
        },
        "HYP-LIN-03": {
            "sentence_length_stats": stats.get("sentence_length"),
            "punctuation": stats.get("punctuation_per_1000_chars"),
            "examples": long_sentence_examples,
            "interpretation": "句长/标点与长句例证可支持句读重组假设；需避免把题材差异误判为时期差异。",
        },
        "HYP-LIN-04": {
            "appellations": (stats.get("appellations") or [])[:15],
            "latin_tokens": stats.get("latin_tokens"),
            "examples": appellation_examples,
            "interpretation": "称谓与外来词形可回溯到作品页码；现代译名不应自动替代历史译名。",
        },
        "HYP-LIN-05": {
            "scene_distribution": stats.get("scene_distribution"),
            "examples": dialogue_examples,
            "interpretation": "对话样本可支持话轮、语气词和称谓规则；叙述者介入需结合议论标签与原文语境。",
        },
        "HYP-LIN-06": {
            "work_distribution": stats.get("work_distribution"),
            "period_distribution": stats.get("period_distribution"),
            "work_count": work_count,
            "interpretation": "时期元数据不足时保持未知；不同原作类型应分作品/子文类建模。",
        },
    }

    updated = []
    for hypothesis in hypotheses:
        code = hypothesis.get("rule_code")
        check = checks.get(code, {})
        examples = check.get("examples") or []
        item = dict(hypothesis)
        item["evidence"] = {**(item.get("evidence") or {}), "check": check, "verified_in_corpus": bool(examples)}
        if examples:
            first = examples[0]
            item["positive_example"] = first.get("target_context", "")
            item["modern_example"] = first.get("modern_context", "")
            item["source_work"] = first.get("work", "训练语料")
            item["source_page"] = str(first.get("page", ""))
            item["source_segment_id"] = first.get("segment_id", "")
            item["support_count"] = len(examples)
            item["evidence_level"] = "hypothesis_with_corpus_examples"
            item["confidence"] = 0.28
        updated.append(item)
    return updated
