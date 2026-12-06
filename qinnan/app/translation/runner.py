from __future__ import annotations

import json
import re
from typing import Any

from ..db import transaction
from ..providers.errors import ModelNotConfiguredError, ProviderCallError
from ..util import new_id, page_in_ranges, parse_page_ranges, utc_now
from .runtime import load_pack_bundle, normal_translate, style_transfer


def _job(job_id: str) -> dict[str, Any] | None:
    with transaction() as conn:
        row = conn.execute("SELECT * FROM translation_jobs WHERE id=?", (job_id,)).fetchone()
        return dict(row) if row else None


def _update_job(job_id: str, **fields: Any) -> None:
    fields["updated_at"] = utc_now()
    assignments = ", ".join(f"{key}=?" for key in fields)
    with transaction() as conn:
        conn.execute(f"UPDATE translation_jobs SET {assignments} WHERE id=?", list(fields.values()) + [job_id])


def _chunk_source(file_id: str, page_ranges: list[list[int]] | None, max_chars: int) -> list[dict[str, Any]]:
    with transaction() as conn:
        file_row = conn.execute("SELECT * FROM files WHERE id=?", (file_id,)).fetchone()
        if not file_row:
            raise FileNotFoundError("待翻译文献不存在。")
        segments = [dict(row) for row in conn.execute(
            "SELECT * FROM segments WHERE file_id=? ORDER BY page_start, para_index", (file_id,)
        ).fetchall()]
    if not segments:
        raise RuntimeError("文献尚未解析出可翻译文本；扫描版请先 OCR 或人工校订。")
    page_count = int(file_row["page_count"] or 0) or max((int(s["page_end"] or 0) for s in segments), default=0) + 1
    ranges = parse_page_ranges(page_ranges, max(1, page_count))
    selected = []
    for segment in segments:
        start = int(segment.get("page_start") or 0)
        end = int(segment.get("page_end") or start)
        if any(page_in_ranges(page, ranges) for page in range(start, end + 1)):
            selected.append(segment)
    if not selected:
        raise RuntimeError("所选页码范围内没有文本。")

    chunks = []
    current_texts: list[str] = []
    current_len = 0
    current_meta = None

    def flush() -> None:
        nonlocal current_texts, current_len, current_meta
        if current_texts and current_meta:
            chunks.append({
                "source_text": "\n".join(current_texts).strip(),
                "chapter": current_meta.get("chapter", ""),
                "page_start": current_meta.get("page_start", 0),
                "page_end": current_meta.get("page_end", 0),
            })
        current_texts = []
        current_len = 0
        current_meta = None

    for segment in selected:
        text = (segment.get("text_clean") or segment.get("text_raw") or "").strip()
        if not text:
            continue
        meta = {
            "chapter": segment.get("chapter", ""),
            "page_start": int(segment.get("page_start") or 0),
            "page_end": int(segment.get("page_end") or 0),
        }
        if current_meta and (
            meta["chapter"] != current_meta.get("chapter")
            or current_len + len(text) > max_chars
        ):
            flush()
        if current_meta is None:
            current_meta = meta
        current_texts.append(text)
        current_len += len(text)
        current_meta["page_end"] = meta["page_end"]
        if current_len >= max_chars:
            flush()
    flush()
    for index, chunk in enumerate(chunks):
        chunk["chunk_index"] = index
    return chunks


def resolve_flow_mode(pack: dict[str, Any], manifest: dict[str, Any] | None = None, flow_mode: str = "") -> str:
    """Resolve and validate the requested flow without imposing Lin Shu's rule on other writers."""
    manifest = manifest or {}
    writer_key = pack.get("writer_key") or manifest.get("writer_key") or ""
    is_lin_shu = writer_key == "lin_shu"
    requested = (flow_mode or "").strip() or ("two_stage" if is_lin_shu else "direct_translation")
    if requested not in {"two_stage", "direct_translation", "direct_zh"}:
        raise RuntimeError("未知翻译流程；可选 two_stage、direct_translation 或 direct_zh。")
    if is_lin_shu and requested != "two_stage":
        raise RuntimeError("林纾风格包强制使用“外文→普通中文→林纾风格译文”两阶段流程，不能用一次直接模仿调用替代。")
    return requested


def create_translation_job(
    *,
    name: str,
    source_file_id: str,
    pack_id: str,
    flow_mode: str = "",
    source_lang: str = "auto",
    page_ranges: list[list[int]] | None = None,
    chunk_chars: int = 1600,
    glossary: dict[str, str] | None = None,
    model_config_ids: dict[str, str] | None = None,
    options: dict[str, Any] | None = None,
) -> dict[str, Any]:
    bundle = load_pack_bundle(pack_id)
    pack = bundle["row"]
    manifest = bundle.get("manifest") or {}
    flow_type = pack.get("flow_type") or manifest.get("flow_type") or "two_stage_available"
    flow_mode = resolve_flow_mode(pack, manifest, flow_mode)

    chunks = _chunk_source(source_file_id, page_ranges, int(chunk_chars or 1600))
    if flow_mode == "direct_zh":
        sample = "\n".join(chunk["source_text"] for chunk in chunks[:4])
        cjk_chars = len(re.findall(r"[\u4e00-\u9fff]", sample))
        latin_words = len(re.findall(r"[A-Za-z]+", sample))
        if source_lang in {"en", "fr", "de", "es", "other"} or (cjk_chars < max(20, latin_words * 2)):
            raise RuntimeError("中文直接风格迁移只适用于中文源文本；外文文献必须使用两阶段流程，先翻译为普通中文。")
    job_id = new_id("tr")
    config = {
        "flow_mode": flow_mode,
        "source_lang": source_lang,
        "page_ranges": page_ranges or [],
        "chunk_chars": int(chunk_chars or 1600),
        "model_config_ids": model_config_ids or {},
        "options": options or {},
    }
    with transaction() as conn:
        file_row = conn.execute("SELECT original_name FROM files WHERE id=?", (source_file_id,)).fetchone()
        conn.execute(
            """INSERT INTO translation_jobs(id,name,source_file_id,pack_id,pack_key,pack_version,writer_name,
               flow_type,source_lang,status,stage,progress,config,counts,glossary,context_summary,created_at,updated_at)
               VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                job_id,
                name or (file_row["original_name"] if file_row else "翻译任务"),
                source_file_id,
                pack_id,
                pack.get("pack_key", ""),
                pack.get("version", ""),
                pack.get("writer_name", ""),
                flow_type,
                source_lang,
                "draft",
                "created",
                0,
                json.dumps(config, ensure_ascii=False),
                json.dumps({"chunks": len(chunks), "completed": 0}, ensure_ascii=False),
                json.dumps(glossary or {}, ensure_ascii=False),
                "",
                utc_now(),
                utc_now(),
            ),
        )
        for chunk in chunks:
            conn.execute(
                """INSERT INTO translation_chunks(id,job_id,chunk_index,chapter,page_start,page_end,source_text,
                   status,fingerprint,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?)""",
                (
                    new_id("tchunk"), job_id, chunk["chunk_index"], chunk["chapter"], chunk["page_start"],
                    chunk["page_end"], chunk["source_text"], "pending", "", utc_now(),
                ),
            )
    return _job(job_id) or {}


def _merge_terms(glossary: dict[str, str], terms: list[dict[str, str]]) -> dict[str, str]:
    for term in terms or []:
        source = (term.get("source") or "").strip()
        target = (term.get("target") or "").strip()
        if source and target and source not in glossary:
            glossary[source] = target
        elif source and target and glossary.get(source) != target:
            # Keep first established translation to reduce drift; record variants with suffix? Keep stable.
            glossary.setdefault(f"{source}（异译）", target)
    return glossary


def run_translation_job(job_id: str) -> dict[str, Any]:
    job = _job(job_id)
    if not job:
        raise FileNotFoundError(job_id)
    config = json.loads(job.get("config") or "{}")
    model_ids = config.get("model_config_ids") or {}
    glossary = json.loads(job.get("glossary") or "{}")
    context_summary = job.get("context_summary") or ""
    flow_mode = config.get("flow_mode", "two_stage")

    with transaction() as conn:
        chunks = [dict(row) for row in conn.execute(
            "SELECT * FROM translation_chunks WHERE job_id=? ORDER BY chunk_index", (job_id,)
        ).fetchall()]
    total = len(chunks)
    _update_job(job_id, status="running", error="", started_at=job.get("started_at") or utc_now())

    completed = sum(1 for chunk in chunks if chunk["status"] == "completed")
    try:
        for chunk in chunks:
            if chunk["status"] == "completed":
                continue
            current_job = _job(job_id) or {}
            if current_job.get("status") in {"cancelling", "cancelled"}:
                _update_job(job_id, status="cancelled", stage="cancelled")
                return current_job
            chunk_id = chunk["id"]
            locator = f"{chunk.get('chapter') or '未标注章节'}；第 {int(chunk.get('page_start') or 0)+1}-{int(chunk.get('page_end') or 0)+1} 页"
            call_ids = json.loads(chunk.get("call_ids") or "[]")
            retrieval = {}
            consistency = {}
            try:
                with transaction() as conn:
                    conn.execute(
                        "UPDATE translation_chunks SET status=?, error='', attempts=attempts+1, updated_at=? WHERE id=?",
                        ("stage1_running" if flow_mode == "two_stage" else "stage2_running", utc_now(), chunk_id),
                    )

                normal_text = chunk.get("normal_text") or ""
                stage1_model = ""
                if flow_mode == "two_stage":
                    if not normal_text:
                        stage1 = normal_translate(
                            source_text=chunk["source_text"],
                            job_id=job_id,
                            ref_id=chunk_id,
                            chapter=chunk.get("chapter") or "",
                            page_range=f"{int(chunk.get('page_start') or 0)+1}-{int(chunk.get('page_end') or 0)+1}",
                            source_lang=config.get("source_lang", "auto"),
                            glossary=glossary,
                            context_summary=context_summary[-3000:],
                            recent_context=(chunks[chunk["chunk_index"] - 1].get("styled_text") or "")[-600:] if chunk["chunk_index"] > 0 else "",
                            config_id=model_ids.get("normal_translation", ""),
                        )
                        normal_text = stage1["text"]
                        stage1_model = stage1.get("model", "")
                        call_ids.append(stage1["call_id"])
                        glossary = _merge_terms(glossary, stage1.get("terms") or [])
                        if stage1.get("summary"):
                            context_summary = (context_summary + " | " + stage1["summary"]).strip(" |")[-4000:]
                        with transaction() as conn:
                            conn.execute(
                                "UPDATE translation_chunks SET normal_text=?, call_ids=?, context_used=? WHERE id=?",
                                (normal_text, json.dumps(call_ids), json.dumps({"summary": context_summary[-2000:], "glossary_size": len(glossary)}, ensure_ascii=False), chunk_id),
                            )

                with transaction() as conn:
                    conn.execute(
                        "UPDATE translation_chunks SET status='stage2_running', updated_at=? WHERE id=?",
                        (utc_now(), chunk_id),
                    )
                stage2 = style_transfer(
                    pack_id=job["pack_id"],
                    modern_text=normal_text if flow_mode == "two_stage" else chunk["source_text"],
                    job_id=job_id,
                    ref_id=chunk_id,
                    locator=locator,
                    glossary=glossary,
                    context_summary=context_summary[-3000:],
                    config_id=model_ids.get("stylistic_translation", ""),
                    job_type="translation",
                    stage={
                        "two_stage": "stage2_style_translation",
                        "direct_translation": "direct_source_style_translation",
                        "direct_zh": "direct_style_transfer",
                    }[flow_mode],
                    direct_source=flow_mode == "direct_translation",
                    top_k=(config.get("options") or {}).get("top_k"),
                    rule_limit=(config.get("options") or {}).get("rule_limit"),
                    generation_mode=(config.get("options") or {}).get("generation_mode") or "faithful_translation",
                )
                styled_text = stage2["text"]
                call_ids.append(stage2["call_id"])
                glossary = _merge_terms(glossary, stage2.get("terms") or [])
                retrieval = {
                    "rules": stage2.get("rules", []),
                    "exemplars": [
                        {k: item.get(k) for k in ("exemplar_id", "score", "work_title", "chapter", "page_start", "scene_overlap")}
                        for item in stage2.get("exemplars", [])
                    ],
                    "pack_version": stage2.get("pack_version"),
                    "reference_layer": stage2.get("reference_layer", {}),
                }
                consistency = {
                    "retention": stage2.get("retention"),
                    "forbidden_hits": stage2.get("forbidden_hits"),
                    "reference_audit": stage2.get("reference_audit", {}),
                    "scenes": stage2.get("scenes"),
                    "note": stage2.get("consistency_note", ""),
                    "stage1_model": stage1_model,
                    "style_model": stage2.get("model", ""),
                }
                with transaction() as conn:
                    conn.execute(
                        """UPDATE translation_chunks SET normal_text=?, styled_text=?, status='completed',
                           retrieval=?, consistency=?, call_ids=?, error='', updated_at=? WHERE id=?""",
                        (
                            normal_text, styled_text, json.dumps(retrieval, ensure_ascii=False),
                            json.dumps(consistency, ensure_ascii=False), json.dumps(call_ids), utc_now(), chunk_id,
                        ),
                    )
                completed += 1
                _update_job(
                    job_id,
                    progress=round(completed / max(1, total), 3),
                    stage="translating",
                    glossary=json.dumps(glossary, ensure_ascii=False),
                    context_summary=context_summary,
                    counts=json.dumps({"chunks": total, "completed": completed}, ensure_ascii=False),
                )
            except (ModelNotConfiguredError, ProviderCallError) as exc:
                with transaction() as conn:
                    conn.execute(
                        "UPDATE translation_chunks SET status='failed', error=?, call_ids=?, updated_at=? WHERE id=?",
                        (str(exc)[:3000], json.dumps(call_ids), utc_now(), chunk_id),
                    )
                _update_job(job_id, status="failed", stage="failed", error=str(exc)[:3000], glossary=json.dumps(glossary, ensure_ascii=False), context_summary=context_summary)
                raise
            except Exception as exc:
                with transaction() as conn:
                    conn.execute(
                        "UPDATE translation_chunks SET status='failed', error=?, call_ids=?, updated_at=? WHERE id=?",
                        (str(exc)[:3000], json.dumps(call_ids), utc_now(), chunk_id),
                    )
                _update_job(job_id, status="partially_failed", error=str(exc)[:3000], glossary=json.dumps(glossary, ensure_ascii=False), context_summary=context_summary)
                raise
        _update_job(job_id, status="completed", stage="done", progress=1.0, finished_at=utc_now(), glossary=json.dumps(glossary, ensure_ascii=False), context_summary=context_summary)
        return _job(job_id) or {}
    except Exception:
        # State is persisted per chunk; resume skips completed chunks.
        raise
