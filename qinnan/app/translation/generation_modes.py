from __future__ import annotations

from typing import Any

MODES: dict[str, dict[str, Any]] = {
    "faithful_translation": {
        "id": "faithful_translation",
        "label": "忠实翻译模式",
        "default_for_translators": True,
        "allows_surface_style": True,
        "allows_substantive_addition": False,
        "allows_commentary": False,
        "allows_abridgement": False,
        "requires_audit_log": False,
        "description": "以外文→普通中文→风格译文的第二阶段为默认；只做文体、句法、称谓和节奏调整，不新增人物、事件、因果、数字或事实背景。",
    },
    "strict_faithful": {
        "id": "strict_faithful",
        "label": "严格忠实模式",
        "default_for_translators": False,
        "allows_surface_style": True,
        "allows_substantive_addition": False,
        "allows_commentary": False,
        "allows_abridgement": False,
        "requires_audit_log": False,
        "description": "关闭一切增补、评点、比喻延展和压缩；仅保留有原文/语料证据支持的句法、虚词、称谓与节奏转换。",
    },
    "lin_adaptive_retelling": {
        "id": "lin_adaptive_retelling",
        "label": "林译式译写/演述模式",
        "default_for_translators": False,
        "writer_keys": ["lin_shu"],
        "requires_explicit_opt_in": True,
        "allows_surface_style": True,
        "allows_substantive_addition": "limited",
        "allows_commentary": True,
        "allows_abridgement": "limited",
        "requires_audit_log": True,
        "description": "仅在用户显式选择时启用；允许按钱锺书、郑振铎研究佐证的有限渲染、插话、比喻延展、评点收束和压缩，但不得新增关键人物/事件/因果，且必须记录规则与增补类型。",
    },
}

MODE_ALIASES = {
    "faithful": "faithful_translation",
    "standard": "faithful_translation",
    "strict": "strict_faithful",
    "adaptive": "lin_adaptive_retelling",
    "linshu_adaptive": "lin_adaptive_retelling",
    "retelling": "lin_adaptive_retelling",
}


def normalize_mode(mode: str | None, writer_key: str = "") -> str:
    key = (mode or "faithful_translation").strip()
    key = MODE_ALIASES.get(key, key)
    if key == "lin_adaptive_retelling" and writer_key and writer_key != "lin_shu":
        # 研究层目前只对林纾给出可审计的演述规则；其他作家不得借用林纾增补规则。
        return "faithful_translation"
    if key not in MODES:
        return "faithful_translation"
    return key


def mode_contract(mode: str | None, writer_key: str = "", research_layer: dict[str, Any] | None = None) -> dict[str, Any]:
    mode_id = normalize_mode(mode, writer_key)
    spec = dict(MODES[mode_id])
    blocked_rule_ids: list[str] = []
    enabled_rule_ids: list[str] = []
    research_rules = (research_layer or {}).get("rules") or []
    for rule in research_rules:
        default_in = rule.get("default_enabled_in")
        rule_id = rule.get("rule_id", "")
        if mode_id == "lin_adaptive_retelling":
            if default_in in {"adaptive_retelling", "all", "faithful_translation"}:
                enabled_rule_ids.append(rule_id)
            else:
                blocked_rule_ids.append(rule_id)
        elif mode_id == "strict_faithful":
            if default_in in {"faithful_translation", "all"} and rule.get("kind") not in {
                "adaptive_amplification", "dialogue_balance_insertion", "metaphor_extension",
                "narrator_commentary_closure", "abridgement_compression",
            }:
                enabled_rule_ids.append(rule_id)
            else:
                blocked_rule_ids.append(rule_id)
        else:  # faithful_translation
            if default_in in {"faithful_translation", "all"} and rule.get("kind") not in {
                "adaptive_amplification", "dialogue_balance_insertion", "metaphor_extension",
                "narrator_commentary_closure", "abridgement_compression",
            }:
                enabled_rule_ids.append(rule_id)
            else:
                blocked_rule_ids.append(rule_id)
    spec.update({
        "writer_key": writer_key,
        "enabled_research_rule_ids": enabled_rule_ids,
        "blocked_research_rule_ids": blocked_rule_ids,
        "audit_fields": ["rule_id", "operation_type", "evidence_source", "added_or_deleted_scope", "fact_preservation_check"],
        "content_boundary": "不得新增人物、关键事件、数字、因果或结局；评点必须与叙事事实分层。",
    })
    return spec
