from __future__ import annotations

import difflib
import json
import re
from collections import Counter, defaultdict
from typing import Any

from .features import split_sentences


PUNCT_STRIP = " \t\r\n，。！？；：、“”‘’\"'（）()【】[]《》〈〉…—\-·.,!?;:「」『』"
AMBIGUOUS_TOKENS = {"之", "其", "而", "以", "于", "则", "若", "如", "此", "彼", "尔", "余", "吾"}


def _clean_span(text: str) -> str:
    return (text or "").strip(PUNCT_STRIP).strip()


def _has_cjk(text: str) -> bool:
    return bool(re.search(r"[\u4e00-\u9fff]", text or ""))


def scene_list(value: Any) -> list[str]:
    if isinstance(value, list):
        return [str(item) for item in value]
    if isinstance(value, str):
        try:
            parsed = json.loads(value or "[]")
            if isinstance(parsed, list):
                return [str(item) for item in parsed]
        except json.JSONDecodeError:
            pass
        return [item for item in re.split(r"[,，;；]", value) if item.strip()]
    return []


def page_label(pair: dict[str, Any]) -> str:
    chapter = str(pair.get("chapter") or "")
    pdf_match = re.search(r"PDF\s*第\s*(\d+)(?:\s*[–\-—~]\s*(\d+))?\s*页", chapter)
    if pdf_match:
        start = pdf_match.group(1)
        end = pdf_match.group(2)
        return f"{start}-{end}" if end and end != start else start
    try:
        start_int = int(pair.get("page_start") or 0) + 1
        end_int = int(pair.get("page_end") or pair.get("page_start") or 0) + 1
        if start_int <= 0:
            return ""
        return str(start_int) if start_int == end_int else f"{start_int}-{end_int}"
    except (TypeError, ValueError):
        return ""


def context_at(text: str, start: int, end: int, radius: int = 36) -> str:
    left = max(0, start - radius)
    right = min(len(text), end + radius)
    return (text[left:right] or "").replace("\n", " ").strip()


def build_rule(
    *,
    code: str,
    name: str,
    trigger_scene: str,
    input_features: str,
    action: str,
    modern_example: str,
    positive_example: str,
    source: dict[str, Any],
    occurrences: list[dict[str, Any]],
    counter_examples: list[dict[str, Any]] | None,
    extraction_method: str,
    rule_kind: str,
    confidence_override: float | None = None,
) -> dict[str, Any]:
    pair_ids = {item.get("pair_id") for item in occurrences if item.get("pair_id")}
    works = {item.get("work_title") for item in occurrences if item.get("work_title")}
    support = len(pair_ids) or len(occurrences)
    distinct_works = len(works)
    ambiguous = source.get("modern_span", "") in AMBIGUOUS_TOKENS

    if distinct_works >= 2 and support >= 3:
        evidence_level = "verified_multi_work"
        status = "verified"
        confidence = min(0.82, 0.48 + 0.06 * support + 0.06 * distinct_works)
    elif support >= 2:
        evidence_level = "verified_single_work" if distinct_works <= 1 else "repeated_limited"
        status = "candidate"
        confidence = 0.46
    else:
        evidence_level = "case_only"
        status = "low_confidence"
        confidence = 0.22
    if ambiguous:
        confidence = min(confidence, 0.52)
    if confidence_override is not None:
        confidence = confidence_override

    evidence = {
        "rule_kind": rule_kind,
        "modern_span": source.get("modern_span", ""),
        "target_span": source.get("target_span", ""),
        "occurrences": occurrences[:15],
        "pair_ids": sorted(pid for pid in pair_ids if pid),
        "works": sorted(work for work in works if work),
        "verification": "原文例句与页码来自训练集样本对；支持数按不同样本对统计。",
    }
    return {
        "rule_code": code,
        "name": name[:180],
        "trigger_scene": (trigger_scene or "综合")[:120],
        "input_features": input_features[:1200],
        "action": action[:2400],
        "positive_example": positive_example[:1400],
        "modern_example": modern_example[:1400],
        "source_work": source.get("work_title", ""),
        "source_chapter": source.get("chapter", ""),
        "source_page": source.get("page_label", ""),
        "source_segment_id": source.get("segment_id", ""),
        "support_count": int(support),
        "distinct_works": int(distinct_works),
        "period_scope": source.get("period", "") or "语料未标注时期",
        "genre_scope": source.get("genre", "") or "语料未标注文类",
        "exclusions": (
            "专有名词、人名地名、直接引语边界或语义不匹配时不得机械替换；"
            "不得因风格化而增删人物、事件、数字或因果关系。"
            + ("该词为多义虚词，必须结合句法判断。" if ambiguous else "")
        ),
        "counter_examples": json.dumps(counter_examples or [], ensure_ascii=False),
        "evidence_level": evidence_level,
        "confidence": round(float(confidence), 3),
        "status": status,
        "extraction_method": extraction_method,
        "evidence": evidence,
    }


def _occurrence(pair: dict[str, Any], modern: str, target: str, m_start: int, m_end: int,
                t_start: int, t_end: int) -> dict[str, Any]:
    return {
        "pair_id": pair.get("id", ""),
        "segment_id": pair.get("target_segment_id", ""),
        "work_title": pair.get("work_title", ""),
        "chapter": pair.get("chapter", ""),
        "page_label": page_label(pair),
        "page_start": pair.get("page_start", 0),
        "scene_tags": scene_list(pair.get("scene_tags")),
        "modern_context": context_at(modern, m_start, m_end),
        "target_context": context_at(target, t_start, t_end),
    }


def extract_alignment_rules(pairs: list[dict[str, Any]], code_prefix: str = "R") -> list[dict[str, Any]]:
    aggregated: dict[tuple[str, str], dict[str, Any]] = {}
    for pair in pairs:
        modern = pair.get("modern_text") or ""
        target = pair.get("target_text") or ""
        if not modern or not target:
            continue
        matcher = difflib.SequenceMatcher(None, modern, target, autojunk=False)
        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if tag == "equal":
                continue
            modern_raw = modern[i1:i2]
            target_raw = target[j1:j2]
            modern_span = _clean_span(modern_raw)
            target_span = _clean_span(target_raw)
            if len(modern_span) > 24 or len(target_span) > 32:
                continue
            if re.search(r"[。！？\n]", modern_span + target_span):
                continue
            if modern_span and not _has_cjk(modern_span):
                continue
            if target_span and not _has_cjk(target_span):
                continue
            if modern_span and target_span and modern_span == target_span:
                continue
            if not modern_span and not target_span:
                continue
            key = (modern_span, target_span)
            item = aggregated.setdefault(
                key,
                {
                    "modern_span": modern_span,
                    "target_span": target_span,
                    "modern_raw": modern_raw,
                    "target_raw": target_raw,
                    "occurrences": [],
                },
            )
            if len(item["occurrences"]) < 30:
                item["occurrences"].append(_occurrence(pair, modern, target, i1, i2, j1, j2))

    ordered = sorted(
        aggregated.values(),
        key=lambda item: (len({o["pair_id"] for o in item["occurrences"]}), len(item["occurrences"])),
        reverse=True,
    )
    rules = []
    for index, item in enumerate(ordered[:80], start=1):
        modern_span = item["modern_span"]
        target_span = item["target_span"]
        occurrences = item["occurrences"]
        scene_counter = Counter(tag for occ in occurrences for tag in occ.get("scene_tags") or [])
        trigger_scene = scene_counter.most_common(1)[0][0] if scene_counter else "综合"
        first = occurrences[0]
        source = {
            "work_title": first.get("work_title", ""),
            "chapter": first.get("chapter", ""),
            "page_label": first.get("page_label", ""),
            "segment_id": first.get("segment_id", ""),
            "modern_span": modern_span,
            "target_span": target_span,
        }
        counter_examples = []
        if modern_span and target_span:
            for pair in pairs:
                modern_text = pair.get("modern_text") or ""
                target_text = pair.get("target_text") or ""
                position = modern_text.find(modern_span)
                if position < 0 or target_span in target_text:
                    continue
                counter_examples.append(
                    {
                        **_occurrence(
                            pair,
                            modern_text,
                            target_text,
                            position,
                            position + len(modern_span),
                            max(0, target_text.find(target_span)),
                            max(0, target_text.find(target_span)) + len(target_span),
                        ),
                        "reason": "普通中文出现同一输入片段，但真实目标文本未采用该对应形式；说明规则有适用条件。",
                    }
                )
                if len(counter_examples) >= 2:
                    break

        if modern_span and target_span:
            name = f"表达转换：“{modern_span}”→“{target_span}”"
            input_features = f"普通中文片段包含“{modern_span}”；常见场景：{trigger_scene}。"
            action = (
                f"在保持人物、事件、数字和因果不变的前提下，将匹配语境中的“{modern_span}”"
                f"按目标语料习惯重组为“{target_span}”。必须结合句法判断，不能逐字全局替换。"
            )
        elif modern_span:
            name = f"省略/合并：“{modern_span}”"
            input_features = f"普通中文包含可由上下文吸收的“{modern_span}”；常见场景：{trigger_scene}。"
            action = "目标文本常省略或合并该成分。省略前必须确认语义、语气和指代仍然清楚，不得删除情节信息。"
        else:
            name = f"衔接/语气增补：“{target_span}”"
            input_features = f"需要补足句读、语气或衔接的{trigger_scene}场景。"
            action = f"可按目标语句节奏增加“{target_span}”等衔接或语气成分；不得新增人物、评价、典故或情节。"

        rules.append(
            build_rule(
                code=f"{code_prefix}-ALIGN-{index:03d}",
                name=name,
                trigger_scene=trigger_scene,
                input_features=input_features,
                action=action,
                modern_example=first.get("modern_context", ""),
                positive_example=first.get("target_context", ""),
                source=source,
                occurrences=occurrences,
                counter_examples=counter_examples,
                extraction_method="local_alignment_v1",
                rule_kind="alignment",
            )
        )
    return rules


def _pair_lengths(pair: dict[str, Any]) -> tuple[int, int]:
    modern_sentences = split_sentences(pair.get("modern_text") or "")
    target_sentences = split_sentences(pair.get("target_text") or "")
    modern_len = sum(len(re.findall(r"[\u4e00-\u9fffA-Za-z0-9]", s)) for s in modern_sentences)
    target_len = sum(len(re.findall(r"[\u4e00-\u9fffA-Za-z0-9]", s)) for s in target_sentences)
    return modern_len, target_len


def structural_rules(pairs: list[dict[str, Any]], stats: dict[str, Any], code_prefix: str = "R") -> list[dict[str, Any]]:
    rules = []
    usable = [pair for pair in pairs if len(pair.get("target_text") or "") > 120 and len(pair.get("modern_text") or "") > 80]
    if usable:
        lengths = [(pair, *_pair_lengths(pair)) for pair in usable]
        modern_mean = sum(item[1] for item in lengths) / max(1, len(lengths))
        target_mean = sum(item[2] for item in lengths) / max(1, len(lengths))
        ratio = target_mean / max(1, modern_mean)
        if abs(ratio - 1.0) >= 0.08:
            if ratio < 1:
                representative = min(lengths, key=lambda item: item[2] / max(1, item[1]))[0]
                name = "句读压缩与意群重组"
                action = (
                    f"统计显示目标样本平均长度约为合成普通中文的 {ratio:.2f} 倍。"
                    "应按意群合并冗余现代虚词与流水句，调整句读节奏；不得删除人物、事件、数字和因果。"
                )
                features = "普通中文句子较长、虚词较多或连续流水句；叙述/景物/动作场景优先检查。"
            else:
                representative = max(lengths, key=lambda item: item[2] / max(1, item[1]))[0]
                name = "句读展开与节奏补足"
                action = (
                    f"统计显示目标样本平均长度约为合成普通中文的 {ratio:.2f} 倍。"
                    "可将过长的现代句拆分为短句，并按目标习惯补足主语、指代或语气衔接；不得新增情节。"
                )
                features = "普通中文信息密集、从句嵌套或指代不清时。"
            occurrences = [
                {
                    "pair_id": pair.get("id", ""),
                    "segment_id": pair.get("target_segment_id", ""),
                    "work_title": pair.get("work_title", ""),
                    "chapter": pair.get("chapter", ""),
                    "page_label": page_label(pair),
                    "scene_tags": scene_list(pair.get("scene_tags")),
                    "modern_context": (pair.get("modern_text") or "")[:180],
                    "target_context": (pair.get("target_text") or "")[:180],
                }
                for pair in usable[:15]
            ]
            source = {
                "work_title": representative.get("work_title", ""),
                "chapter": representative.get("chapter", ""),
                "page_label": page_label(representative),
                "segment_id": representative.get("target_segment_id", ""),
                "modern_span": "",
                "target_span": "",
            }
            rules.append(
                build_rule(
                    code=f"{code_prefix}-STRUCT-001",
                    name=name,
                    trigger_scene="综合/叙述",
                    input_features=features,
                    action=action,
                    modern_example=(representative.get("modern_text") or "")[:500],
                    positive_example=(representative.get("target_text") or "")[:500],
                    source=source,
                    occurrences=occurrences,
                    counter_examples=[],
                    extraction_method="local_statistics_v1",
                    rule_kind="sentence_length",
                    confidence_override=0.58 if len({p.get("work_title") for p in usable}) >= 2 else 0.42,
                )
            )

    dialogue_pairs = [
        pair for pair in pairs
        if "对话" in scene_list(pair.get("scene_tags")) or "“" in (pair.get("target_text") or "") or "曰" in (pair.get("target_text") or "")
    ]
    if len(dialogue_pairs) >= 1:
        first = dialogue_pairs[0]
        occurrences = [
            {
                "pair_id": pair.get("id", ""),
                "segment_id": pair.get("target_segment_id", ""),
                "work_title": pair.get("work_title", ""),
                "chapter": pair.get("chapter", ""),
                "page_label": page_label(pair),
                "scene_tags": ["对话"],
                "modern_context": (pair.get("modern_text") or "")[:220],
                "target_context": (pair.get("target_text") or "")[:220],
            }
            for pair in dialogue_pairs[:15]
        ]
        rules.append(
            build_rule(
                code=f"{code_prefix}-SCENE-DIALOGUE",
                name="对话人称与话轮处理",
                trigger_scene="对话",
                input_features="包含引号、问答、命令、感叹或说话动词的段落。",
                action=(
                    "保留说话人、听话人、话轮顺序和信息内容；按语料中的对话标记、称谓和语气词重组句子，"
                    "不得把对话改成作者概述，也不得新增笑点或立场。"
                ),
                modern_example=(first.get("modern_text") or "")[:500],
                positive_example=(first.get("target_text") or "")[:500],
                source={
                    "work_title": first.get("work_title", ""),
                    "chapter": first.get("chapter", ""),
                    "page_label": page_label(first),
                    "segment_id": first.get("target_segment_id", ""),
                },
                occurrences=occurrences,
                counter_examples=[],
                extraction_method="local_scene_alignment_v1",
                rule_kind="dialogue",
                confidence_override=0.56 if len({p.get("work_title") for p in dialogue_pairs}) >= 2 else 0.38,
            )
        )

    appellations = (stats or {}).get("appellations") or []
    if appellations:
        top_terms = [item.get("term") for item in appellations[:8] if item.get("term")]
        matching = []
        for pair in pairs:
            target = pair.get("target_text") or ""
            if any(term in target for term in top_terms):
                matching.append(pair)
                if len(matching) >= 15:
                    break
        if matching:
            first = matching[0]
            rules.append(
                build_rule(
                    code=f"{code_prefix}-CONSIST-APPELLATION",
                    name="人名称谓与身份词一致性",
                    trigger_scene="对话/叙述",
                    input_features=f"出现高频称谓或身份词：{ '、'.join(top_terms[:6]) }。",
                    action=(
                        "同一人物的姓名、字号、亲属/社会称谓和音译名应沿用语料证据中的形式并保持前后一致；"
                        "不得在段落间无依据更换称谓，不得改变人物关系。"
                    ),
                    modern_example=(first.get("modern_text") or "")[:400],
                    positive_example=(first.get("target_text") or "")[:400],
                    source={
                        "work_title": first.get("work_title", ""),
                        "chapter": first.get("chapter", ""),
                        "page_label": page_label(first),
                        "segment_id": first.get("target_segment_id", ""),
                    },
                    occurrences=[
                        {
                            "pair_id": pair.get("id", ""),
                            "segment_id": pair.get("target_segment_id", ""),
                            "work_title": pair.get("work_title", ""),
                            "chapter": pair.get("chapter", ""),
                            "page_label": page_label(pair),
                            "target_context": (pair.get("target_text") or "")[:220],
                        }
                        for pair in matching[:10]
                    ],
                    counter_examples=[],
                    extraction_method="local_statistics_v1",
                    rule_kind="appellation_consistency",
                    confidence_override=0.5,
                )
            )
    return rules
