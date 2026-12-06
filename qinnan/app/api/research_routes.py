from __future__ import annotations

import json
from pathlib import Path
from fastapi import APIRouter, HTTPException, Query

from ..config import PROJECT_ROOT
from ..translation.generation_modes import MODES, mode_contract, normalize_mode

RESEARCH_DIR = PROJECT_ROOT / "research"
LAYERS_DIR = RESEARCH_DIR / "layers"

router = APIRouter(prefix="/api/research", tags=["research-guidance"])


def _load_registry() -> dict:
    path = RESEARCH_DIR / "source_registry.json"
    if not path.exists():
        return {"sources": [], "policy": ""}
    return json.loads(path.read_text(encoding="utf-8"))


def _load_layer(writer_key: str) -> dict | None:
    path = LAYERS_DIR / f"{writer_key}.json"
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


@router.get("/sources")
def research_sources() -> dict:
    registry = _load_registry()
    layers = []
    for path in sorted(LAYERS_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        layers.append({
            "writer_key": data.get("writer_key"),
            "writer_name": data.get("writer_name"),
            "version": data.get("version"),
            "rule_count": data.get("rule_count") or len(data.get("rules") or []),
            "primary_research_article": data.get("primary_research_article"),
        })
    registry["extracted_layers"] = layers
    return registry


@router.get("")
def research_for_writer(writer_key: str = Query(...), generation_mode: str = "") -> dict:
    registry = _load_registry()
    source_entries = [s for s in registry.get("sources", []) if s.get("writer_key") == writer_key]
    layer = _load_layer(writer_key)
    mode = normalize_mode(generation_mode or "faithful_translation", writer_key)
    contract = mode_contract(mode, writer_key, layer)
    if not layer:
        return {
            "writer_key": writer_key,
            "available": False,
            "layer": None,
            "sources": source_entries,
            "generation_mode": mode,
            "mode_contract": contract,
            "common_principles": registry.get("policy", ""),
            "note": "本轮未提供可深度抽取的专题研究文章；仅依据作者原文规则训练，不虚构研究观点。编者导言/前言若已登记，可作为可选背景层。",
        }
    rules = layer.get("rules") or []
    enabled = set(contract.get("enabled_research_rule_ids") or [])
    blocked = set(contract.get("blocked_research_rule_ids") or [])
    annotated = []
    for rule in rules:
        item = dict(rule)
        rid = rule.get("rule_id")
        item["mode_enabled"] = rid in enabled or (mode == "lin_adaptive_retelling" and rid in enabled)
        item["mode_blocked"] = rid in blocked
        annotated.append(item)
    layer = dict(layer)
    layer["rules"] = annotated
    return {
        "writer_key": writer_key,
        "available": True,
        "layer": layer,
        "sources": source_entries,
        "generation_mode": mode,
        "mode_contract": contract,
        "common_principles": registry.get("policy", ""),
    }


@router.get("/generation-modes")
def generation_modes(writer_key: str = "", generation_mode: str = "") -> dict:
    mode = normalize_mode(generation_mode or "faithful_translation", writer_key)
    layer = _load_layer(writer_key) if writer_key else None
    return {
        "modes": list(MODES.values()),
        "current": mode_contract(mode, writer_key, layer),
        "note": "林译式演述/增补仅在用户显式选择时启用；严格忠实模式关闭内容增补与评点。",
    }
