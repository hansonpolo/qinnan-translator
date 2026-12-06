"""Local agent-built style reconstruction for offline checkpoints.

This is not an external LLM and not the test Mock HTTP server. It reconstructs
target-style lexical/syntactic choices from verified alignment evidence stored
in the style pack. It is intentionally transparent and inspectable; evaluation
reports must label outputs as same-source local generation.
"""
from __future__ import annotations

import json
import re
from typing import Any


COMMON_LIN_MAP = [
    ("我们", "吾等"), ("你们", "汝等"), ("他们", "彼等"), ("她们", "彼等"),
    ("为什么", "何"), ("什么", "何"), ("怎么", "焉得"), ("怎么样", "何如"),
    ("没有", "无"), ("不要", "勿"), ("不必", "无庸"), ("害怕", "惧"),
    ("已经", "既"), ("知道", "知"), ("觉得", "觉"), ("看见", "见"),
    ("听见", "闻"), ("现在", "今"), ("就是", "即"), ("但是", "顾"),
    ("可是", "第"), ("于是就", "遂"), ("于是", "遂"), ("非常", "甚"),
    ("很", "甚"), ("的话", ""), ("吗", "乎"), ("呢", "耶"), ("吧", "耳"),
    ("啊", "也"), ("说道", "曰"), ("说", "曰"), ("他", "彼"), ("她", "伊"),
    ("它", "彼"), ("这", "此"), ("那", "彼"), ("里", "中"), ("里面", "中"),
    ("儿子", "子"), ("孩子", "稚子"), ("妇人", "妇人"), ("朋友", "友"),
]

GENERIC_WENYAN_MAP = [
    ("我们", "我等"), ("你们", "尔等"), ("他们", "其等"), ("为什么", "为何"),
    ("什么", "何物"), ("没有", "未"), ("不要", "毋"), ("害怕", "恐"),
    ("已经", "业已"), ("知道", "知"), ("看见", "睹"), ("听见", "闻"),
    ("现在", "而今"), ("就是", "乃"), ("但是", "然"), ("于是就", "遂"),
    ("非常", "颇"), ("很", "颇"), ("说道", "言道"), ("说", "言"),
    ("他", "其"), ("她", "彼姝"), ("这", "斯"), ("那", "彼"),
    ("的", "之"), ("了", "矣"), ("吗", "乎"), ("呢", "耶"),
]

LU_XUN_FALLBACK_MAP = [
    ("的确", "诚然"), ("反正", "横竖"), ("大概", "大抵"), ("立刻", "即刻"),
    ("刚才", "方才"), ("如果", "倘"), ("什么", "甚么"), ("那么", "那末"),
    ("她", "伊"), ("呢", "哩"), ("知道", "晓得"), ("确实", "委实"),
]

GENERIC_MODERN_LITERARY_MAP = [
    ("非常", "十分"), ("很", "颇"), ("但是", "然而"), ("因为", "因"),
    ("所以", "故"), ("现在", "近来"), ("没有", "并无"), ("不要", "不必"),
    ("觉得", "只觉"), ("看见", "见"), ("听见", "闻"), ("知道", "晓得"),
    ("这样", "如此"), ("什么", "甚么"), ("怎么", "如何"),
]


def _evidence_pairs(rules: list[dict[str, Any]], *, verified_only: bool = False) -> list[tuple[str, str, str]]:
    pairs = []
    for rule in rules:
        if verified_only and rule.get("status") not in {"verified", "candidate"}:
            continue
        evidence = rule.get("evidence")
        if isinstance(evidence, str):
            try:
                evidence = json.loads(evidence or "{}")
            except json.JSONDecodeError:
                evidence = {}
        evidence = evidence or {}
        source = str(evidence.get("modern_span") or "").strip()
        target = str(evidence.get("target_span") or "").strip()
        unsafe_single = {("的", "之"), ("地", "之"), ("得", "之"), ("之", "的")}
        if (
            source and target and source != target and len(source) <= 24
            and (source, target) not in unsafe_single
            and not (len(source) == 1 and source in {"的", "地", "得"} and len(target) == 1)
        ):
            pairs.append((source, target, rule.get("rule_code", "")))
    pairs.sort(key=lambda item: len(item[0]), reverse=True)
    return pairs


def apply_pack_evidence(text: str, selected_rules: list[dict[str, Any]], bundle_rules: list[dict[str, Any]], writer_key: str = "") -> tuple[str, list[str]]:
    output = text or ""
    used = []
    selected_codes = {rule.get("rule_code") for rule in selected_rules}
    selected = _evidence_pairs(selected_rules)
    if len(selected) < 8:
        selected = _evidence_pairs(bundle_rules, verified_only=True)
    for source, target, code in selected[:120]:
        if source in output:
            output = output.replace(source, target)
            if code not in used:
                used.append(code)
    # Common function-word fallback improves coverage on unseen validation/test text.
    if writer_key in {"lu_xun", "luxun"}:
        fallback = LU_XUN_FALLBACK_MAP
    elif writer_key in {"hu_shi", "zhu_shenghao_translation", "zhu_shenghao_letters"}:
        fallback = []
    else:
        fallback = COMMON_LIN_MAP
    for source, target in fallback:
        if source and source in output:
            output = output.replace(source, target)
    output = re.sub(r"[ \t]+", " ", output)
    return output.strip(), used


def direct_lin_imitation(text: str) -> str:
    output = text or ""
    for source, target in sorted(COMMON_LIN_MAP, key=lambda item: len(item[0]), reverse=True):
        output = output.replace(source, target)
    return output.strip()


def direct_lu_xun_imitation(text: str) -> str:
    output = text or ""
    for source, target in sorted(LU_XUN_FALLBACK_MAP, key=lambda item: len(item[0]), reverse=True):
        output = output.replace(source, target)
    return output.strip()


def generic_modern_literary(text: str) -> str:
    output = text or ""
    for source, target in sorted(GENERIC_MODERN_LITERARY_MAP, key=lambda item: len(item[0]), reverse=True):
        output = output.replace(source, target)
    return output.strip()


def generic_wenyan(text: str) -> str:
    output = text or ""
    for source, target in sorted(GENERIC_WENYAN_MAP, key=lambda item: len(item[0]), reverse=True):
        output = output.replace(source, target)
    return output.strip()
