from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from ..analysis.metrics import content_retention, forbidden_pattern_hits
from ..analysis.retrieval import LexicalRetriever
from ..config import PACK_DIR
from ..db import transaction
from ..model_io import extract_translation, parse_glossary_block
from ..parsers.cleaner import tag_scenes
from ..providers.client import chat_completion
from ..training.prompts import (
    bare_writer_messages,
    generic_style_messages,
    stage1_user_prompt,
    stage2_messages,
    STAGE1_SYSTEM,
)
from ..util import read_json
from .offline_generator import (
    apply_pack_evidence, direct_lin_imitation, direct_lu_xun_imitation,
    generic_modern_literary, generic_wenyan,
)
from .generation_modes import mode_contract, normalize_mode
from .reference_layers import (
    audit_reference_leakage,
    build_reference_prompt,
    load_reference_layer,
    reference_summary,
    reference_system_directive,
)


_BUNDLE_CACHE: dict[str, dict[str, Any]] = {}
RESEARCH_LAYER_DIR = Path(__file__).resolve().parents[2] / "research" / "layers"


def _research_layer(writer_key: str) -> dict[str, Any] | None:
    path = RESEARCH_LAYER_DIR / f"{writer_key}.json"
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def _research_guidance_text(layer: dict[str, Any] | None, contract: dict[str, Any]) -> tuple[str, list[str]]:
    if not layer:
        return "", []
    enabled = set(contract.get("enabled_research_rule_ids") or [])
    lines = [
        "【研究指导规则层｜来源：钱锺书《林纾的翻译》、郑振铎《林琴南先生》等；研究例句属研究佐证，不冒充本次原文逐句核验】",
        f"生成模式：{contract.get('id')}；仅下列规则可用于当前模式。增补类规则必须记录审计，且不得新增关键人物、事件、数字、因果或结局。",
    ]
    used = []
    for rule in layer.get("rules") or []:
        rid = rule.get("rule_code") or rule.get("rule_id")
        if rid not in enabled:
            continue
        used.append(rid)
        src = rule.get("source") or {}
        lines.append(
            f"- {rid} {rule.get('name','')}｜触发：{rule.get('trigger','')}｜动作：{rule.get('action','')}"
            f"｜不适用：{rule.get('do_not_apply','')}｜来源：{src.get('researcher','')}《{src.get('article','')}》"
        )
    return "\n".join(lines)[:16000], used


def clear_cache(pack_id: str = "") -> None:
    if pack_id:
        _BUNDLE_CACHE.pop(pack_id, None)
    else:
        _BUNDLE_CACHE.clear()


def offline_enabled(job_type: str, job_id: str) -> bool:
    if not job_id:
        return False
    table = "training_jobs" if job_type in {"evaluation", "training"} else "translation_jobs"
    try:
        with transaction() as conn:
            row = conn.execute(f"SELECT config FROM {table} WHERE id=?", (job_id,)).fetchone()
        config = json.loads((row["config"] if row else "") or "{}")
        return bool(config.get("offline_agent_generation"))
    except Exception:
        return False


def _pack_row(pack_id: str) -> dict[str, Any] | None:
    with transaction() as conn:
        row = conn.execute("SELECT * FROM packs WHERE id=?", (pack_id,)).fetchone()
        return dict(row) if row else None


def load_pack_bundle(pack_id: str, *, use_cache: bool = True) -> dict[str, Any]:
    if use_cache and pack_id in _BUNDLE_CACHE:
        return _BUNDLE_CACHE[pack_id]
    row = _pack_row(pack_id)
    if not row:
        raise FileNotFoundError(f"风格包不存在：{pack_id}")
    root = Path(row["root_path"])
    # Imported packs may retain a Linux absolute path after moving to Windows.
    # Resolve only by the immutable pack id; never trust a user-supplied path.
    if not root.exists():
        local_root = PACK_DIR / pack_id
        if local_root.exists():
            root = local_root
    manifest = json.loads(row.get("manifest") or "{}")
    playbook = read_json(root / "transformation-playbook.json", {"rules": []})
    anti_patterns = read_json(root / "anti-patterns.json", [])
    profile = read_json(root / "style-profile.json", {})
    index_manifest = read_json(root / "retrieval-index.json", {})
    with transaction() as conn:
        rule_rows = [dict(r) for r in conn.execute(
            "SELECT * FROM rules WHERE pack_id=? ORDER BY confidence DESC, support_count DESC", (pack_id,)
        ).fetchall()]
        exemplar_rows = [dict(r) for r in conn.execute(
            "SELECT * FROM exemplars WHERE pack_id=? ORDER BY id", (pack_id,)
        ).fetchall()]
    for rule in rule_rows:
        for key in ("evidence",):
            if isinstance(rule.get(key), str):
                try:
                    rule[key] = json.loads(rule[key] or "{}")
                except json.JSONDecodeError:
                    rule[key] = {}
    exemplars = []
    for item in exemplar_rows:
        try:
            item["scene_tags"] = json.loads(item.get("scene_tags") or "[]")
        except json.JSONDecodeError:
            item["scene_tags"] = []
        exemplars.append(item)
    vectors = index_manifest.get("vectors") if isinstance(index_manifest, dict) else None
    retriever = LexicalRetriever(exemplars, vectors=vectors if isinstance(vectors, dict) else None)
    profile_md = ""
    profile_path = root / "style-profile.md"
    if profile_path.exists():
        profile_md = profile_path.read_text(encoding="utf-8")
    anti_text = "\n".join(
        f"- [{item.get('code')}] {item.get('category')}：{item.get('description')}"
        for item in (anti_patterns if isinstance(anti_patterns, list) else [])
    )
    bundle = {
        "row": row,
        "manifest": manifest,
        "root": root,
        "playbook": playbook,
        "rules": rule_rows,
        "exemplars": exemplars,
        "retriever": retriever,
        "profile": profile,
        "profile_md": profile_md,
        "anti_patterns": anti_patterns,
        "anti_text": anti_text,
        "index_manifest": index_manifest,
        "defaults": (playbook or {}).get("selection_defaults") or manifest.get("selection_defaults") or {},
        "reference_layer": load_reference_layer(row.get("writer_key", ""), root),
    }
    _BUNDLE_CACHE[pack_id] = bundle
    return bundle


def detect_scenes(text: str) -> list[str]:
    return tag_scenes(text or "")


def select_rules(bundle: dict[str, Any], query: str, scenes: list[str], limit: int = 10) -> list[dict[str, Any]]:
    min_confidence = float(bundle["defaults"].get("min_confidence", 0.55))
    candidates = []
    for rule in bundle.get("rules", []):
        if rule.get("status") != "verified":
            continue
        if float(rule.get("confidence") or 0) < min_confidence:
            continue
        trigger = rule.get("trigger_scene") or ""
        scene_match = any(scene and scene in trigger for scene in scenes) or "综合" in trigger or "全部" in trigger
        score = float(rule.get("confidence") or 0) * 2 + min(2.0, (rule.get("support_count") or 0) / 5)
        if scene_match:
            score += 1.5
        else:
            score -= 0.4
        candidates.append((score, rule, scene_match))
    candidates.sort(key=lambda item: item[0], reverse=True)
    selected = []
    for score, rule, scene_match in candidates[: max(1, int(limit))]:
        selected.append({
            "rule_code": rule.get("rule_code"),
            "name": rule.get("name"),
            "trigger_scene": rule.get("trigger_scene"),
            "action": rule.get("action"),
            "input_features": rule.get("input_features"),
            "positive_example": rule.get("positive_example"),
            "modern_example": rule.get("modern_example"),
            "source": f"{rule.get('source_work','')} {rule.get('source_chapter','')} p.{rule.get('source_page','')}".strip(),
            "confidence": rule.get("confidence"),
            "support_count": rule.get("support_count"),
            "scene_match": scene_match,
            "score": round(score, 3),
        })
    return selected


def retrieve_exemplars(
    bundle: dict[str, Any],
    query: str,
    scenes: list[str],
    top_k: int = 5,
) -> list[dict[str, Any]]:
    results = bundle["retriever"].search(query, scene_tags=scenes, top_k=top_k)
    by_id = {str(item.get("id")): item for item in bundle.get("exemplars", [])}
    detailed = []
    for result in results:
        exemplar = by_id.get(str(result.get("exemplar_id"))) or {}
        detailed.append({
            **result,
            "modern_text": exemplar.get("modern_text", ""),
            "target_text": exemplar.get("target_text", ""),
            "work_title": exemplar.get("work_title", result.get("work_title", "")),
            "chapter": exemplar.get("chapter", result.get("chapter", "")),
            "page_start": exemplar.get("page_start", result.get("page_start", 0)),
            "page_end": exemplar.get("page_end", result.get("page_end", 0)),
            "source_segment_id": exemplar.get("segment_id", ""),
        })
    return detailed


def _format_rules(rules: list[dict[str, Any]]) -> str:
    blocks = []
    for index, rule in enumerate(rules, start=1):
        blocks.append(
            f"{index}. [{rule.get('rule_code')}|置信度{rule.get('confidence')}|支持{rule.get('support_count')}|场景匹配:{rule.get('scene_match')}]\n"
            f"名称：{rule.get('name')}\n触发：{rule.get('trigger_scene')}；特征：{rule.get('input_features')}\n"
            f"动作：{rule.get('action')}\n"
            f"普通中文例：{rule.get('modern_example')}\n目标原例：{rule.get('positive_example')}\n"
            f"出处：{rule.get('source')}"
        )
    return "\n\n".join(blocks)


def _format_exemplars(exemplars: list[dict[str, Any]]) -> str:
    blocks = []
    for index, item in enumerate(exemplars, start=1):
        page = item.get("page_start")
        try:
            page_label = int(page) + 1 if page is not None else "?"
        except (TypeError, ValueError):
            page_label = "?"
        blocks.append(
            f"样例{index}（检索分 {item.get('score')}；{item.get('work_title','')} {item.get('chapter','')} 第{page_label}页）\n"
            f"普通中文：{item.get('modern_text','')[:900]}\n"
            f"作家真实译文：{item.get('target_text','')[:900]}"
        )
    return "\n\n".join(blocks)


def normal_translate(
    *,
    source_text: str,
    job_id: str,
    ref_id: str,
    chapter: str = "",
    page_range: str = "",
    source_lang: str = "auto",
    glossary: dict[str, str] | None = None,
    context_summary: str = "",
    recent_context: str = "",
    config_id: str = "",
    job_type: str = "translation",
) -> dict[str, Any]:
    messages = [
        {"role": "system", "content": STAGE1_SYSTEM},
        {"role": "user", "content": stage1_user_prompt(
            source_text=source_text,
            source_lang=source_lang,
            chapter=chapter,
            page_range=page_range,
            glossary=glossary,
            context_summary=context_summary,
            recent_context=recent_context,
        )},
    ]
    response = chat_completion(
        "normal_translation",
        messages,
        job_type=job_type,
        job_id=job_id,
        ref_id=ref_id,
        stage="stage1_normal_translation",
        purpose="normal_translation",
        config_id=config_id,
    )
    text = extract_translation(response["text"], ["翻译", "译文", "translation", "output"])
    terms = parse_glossary_block(response["text"])
    summary = _extract_simple_tag(response["text"], "摘要")
    warning = _extract_simple_tag(response["text"], "警告")
    return {
        "text": text,
        "terms": terms,
        "summary": summary,
        "warning": warning,
        "call_id": response["call_id"],
        "model": response["model"],
        "config_id": response["config_id"],
        "provider_name": response.get("provider_name", ""),
    }


def _extract_simple_tag(text: str, tag: str) -> str:
    from ..model_io import extract_tag

    return extract_tag(text, tag)


def style_transfer(
    *,
    pack_id: str,
    modern_text: str,
    job_id: str,
    ref_id: str,
    locator: str = "",
    glossary: dict[str, str] | None = None,
    context_summary: str = "",
    config_id: str = "",
    job_type: str = "translation",
    stage: str = "stage2_style_translation",
    top_k: int | None = None,
    rule_limit: int | None = None,
    generation_mode: str = "faithful_translation",
    direct_source: bool = False,
) -> dict[str, Any]:
    bundle = load_pack_bundle(pack_id)
    row = bundle["row"]
    manifest = bundle.get("manifest") or {}
    writer_key = row.get("writer_key", "")
    mode_id = normalize_mode(generation_mode, writer_key)
    research_layer = _research_layer(writer_key)
    contract = mode_contract(mode_id, writer_key, research_layer)
    research_text, research_rule_ids = _research_guidance_text(research_layer, contract)
    defaults = bundle.get("defaults") or {}
    scenes = detect_scenes(modern_text)
    k = int(top_k or defaults.get("top_k") or 5)
    limit = int(rule_limit or defaults.get("rule_limit") or 10)
    retrieved = retrieve_exemplars(bundle, modern_text, scenes, top_k=k)
    rules = select_rules(bundle, modern_text, scenes, limit=limit)
    rules_text = _format_rules(rules)
    if research_text:
        rules_text = rules_text + "\n\n" + research_text
    profile_text = bundle.get("profile_md") or json.dumps(bundle.get("profile") or {}, ensure_ascii=False)[:9000]
    messages = stage2_messages(
        writer_name=row.get("writer_name", ""),
        writer_key=row.get("writer_key", ""),
        flow_type=row.get("flow_type", ""),
        scope=(manifest.get("applicable_scope") or ""),
        style_profile=profile_text,
        rules_text=rules_text,
        exemplars_text=_format_exemplars(retrieved),
        anti_patterns_text=bundle.get("anti_text", ""),
        input_text=modern_text,
        glossary=glossary,
        context_summary=context_summary,
        locator=locator,
        direct_source=direct_source,
    )
    reference_layer = bundle.get("reference_layer") or {}
    if reference_layer.get("enabled"):
        # Full documents precede all style-pack rules and the actual input. This is
        # deliberately per-call because OpenAI-compatible requests are stateless.
        for message in messages:
            if message.get("role") == "system":
                message["content"] = message.get("content", "") + reference_system_directive(reference_layer)
            if message.get("role") == "user":
                message["content"] = build_reference_prompt(reference_layer, contract) + message.get("content", "")
                break
    reference_retry_count = 0
    reference_audit = {"checked": False, "passed": True, "violations": []}
    offline = offline_enabled(job_type, job_id)
    if offline:
        output, used_rule_codes = apply_pack_evidence(
            modern_text, rules, bundle.get("rules", []), writer_key=row.get("writer_key", "")
        )
        terms = []
        consistency_note = (
            "本地代理生成器：使用已回查规则的现代/目标片段证据进行转换；"
            f"调用规则 {len(used_rule_codes)} 条，检索样例 {len(retrieved)} 个；"
            f"生成模式 {mode_id}；研究规则 {','.join(research_rule_ids) or '无'}；同源自测，非外部生成式增补。"
        )
        response = {
            "call_id": "", "model": "offline-agent-rule-v1", "config_id": "",
            "provider_name": "local-agent-generator",
        }
    else:
        response = chat_completion(
            "stylistic_translation",
            messages,
            job_type=job_type,
            job_id=job_id,
            ref_id=ref_id,
            stage=stage,
            purpose="stylistic_translation",
            config_id=config_id,
            pack_id=pack_id,
            pack_version=row.get("version", ""),
        )
        output = extract_translation(response["text"], ["译文", "translation", "output", "风格译文"])
        terms = parse_glossary_block(response["text"])
        consistency_note = _extract_simple_tag(response["text"], "一致性说明")

    reference_audit = audit_reference_leakage(output, reference_layer, input_text=modern_text)
    if reference_layer.get("enabled") and not reference_audit.get("passed") and not offline:
        # Keep the original full reference context, reject the leaking answer, and
        # allow exactly one corrective generation. Never silently delete source text.
        retry_messages = messages + [
            {"role": "assistant", "content": response["text"]},
            {"role": "user", "content": (
                "上一段输出违反了灵魂资料保密边界，复述了内在参考内容或阅读说明。"
                "请重新完成本次普通中文输入的翻译。灵魂资料只能影响情感与叙事底色，"
                "不得出现林纾生平、人格说明、文件标题、参考例句或阅读心得；只输出译文及既有标签。"
            )},
        ]
        response = chat_completion(
            "stylistic_translation",
            retry_messages,
            job_type=job_type,
            job_id=job_id,
            ref_id=ref_id,
            stage=stage + "_reference_leakage_retry",
            purpose="stylistic_translation",
            config_id=config_id,
            pack_id=pack_id,
            pack_version=row.get("version", ""),
        )
        reference_retry_count = 1
        output = extract_translation(response["text"], ["译文", "translation", "output", "风格译文"])
        terms = parse_glossary_block(response["text"])
        consistency_note = _extract_simple_tag(response["text"], "一致性说明")
        reference_audit = audit_reference_leakage(output, reference_layer, input_text=modern_text)
    reference_audit["retry_count"] = reference_retry_count
    if reference_layer.get("enabled") and not reference_audit.get("passed"):
        raise RuntimeError("林纾灵魂参考层泄漏检查未通过；已阻止该段输出，请重试或检查模型是否遵循指令。")

    retention = content_retention(modern_text, output, glossary)
    forbidden = forbidden_pattern_hits(output, bundle.get("profile") or {})
    return {
        "text": output,
        "terms": terms,
        "consistency_note": consistency_note,
        "retention": retention,
        "forbidden_hits": forbidden,
        "scenes": scenes,
        "rules": rules,
        "exemplars": retrieved,
        "call_id": response.get("call_id", ""),
        "model": response.get("model", ""),
        "config_id": response.get("config_id", ""),
        "provider_name": response.get("provider_name", ""),
        "pack_version": row.get("version", ""),
        "pack_key": row.get("pack_key", ""),
        "generation_mode": mode_id,
        "mode_contract": contract,
        "research_rule_ids": research_rule_ids,
        "reference_layer": reference_summary(reference_layer),
        "reference_audit": reference_audit,
    }


def baseline_translate(
    *,
    arm: str,
    writer_name: str,
    modern_text: str,
    job_id: str,
    ref_id: str,
    config_id: str = "",
    pack_id: str = "",
) -> dict[str, Any]:
    if arm == "bare":
        messages = bare_writer_messages(writer_name, modern_text)
        stage = "baseline_bare_writer"
    elif arm == "generic":
        messages = generic_style_messages(modern_text)
        stage = "baseline_generic_style"
    else:
        raise ValueError(f"未知基线类型：{arm}")
    if offline_enabled("evaluation", job_id):
        is_lu_xun = "鲁迅" in writer_name
        is_hu = "胡适" in writer_name
        is_letters = "情书" in writer_name
        is_zhu_trans = ("朱生豪" in writer_name and not is_letters) or "译文" in writer_name
        if arm == "bare":
            if is_lu_xun:
                text, model_name = direct_lu_xun_imitation(modern_text), "offline-agent-luxun-direct-v1"
            elif is_hu:
                text, model_name = direct_lu_xun_imitation(modern_text), "offline-agent-hushi-direct-v1"
            elif is_letters:
                text, model_name = direct_lu_xun_imitation(modern_text), "offline-agent-letters-direct-v1"
            elif is_zhu_trans:
                text, model_name = direct_lu_xun_imitation(modern_text), "offline-agent-zhutrans-direct-v1"
            else:
                text, model_name = direct_lin_imitation(modern_text), "offline-agent-direct-v1"
        else:
            if is_lu_xun:
                text, model_name = generic_modern_literary(modern_text), "offline-agent-luxun-generic-v1"
            elif is_hu:
                text, model_name = generic_modern_literary(modern_text), "offline-agent-hushi-generic-academic-v1"
            elif is_letters:
                text, model_name = generic_modern_literary(modern_text), "offline-agent-letters-generic-v1"
            elif is_zhu_trans:
                text, model_name = generic_modern_literary(modern_text), "offline-agent-zhutrans-generic-v1"
            else:
                text, model_name = generic_wenyan(modern_text), "offline-agent-generic-v1"
        return {
            "text": text,
            "call_id": "",
            "model": model_name,
            "config_id": "",
            "provider_name": "local-agent-generator",
        }
    response = chat_completion(
        "stylistic_translation",
        messages,
        job_type="evaluation",
        job_id=job_id,
        ref_id=ref_id,
        stage=stage,
        purpose="evaluation_baseline",
        config_id=config_id,
        pack_id=pack_id,
    )
    text = extract_translation(response["text"], ["译文", "翻译", "output", "translation"])
    return {
        "text": text,
        "call_id": response["call_id"],
        "model": response["model"],
        "config_id": response["config_id"],
        "provider_name": response.get("provider_name", ""),
    }
