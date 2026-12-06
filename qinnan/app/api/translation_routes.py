from __future__ import annotations

import json

from fastapi import APIRouter, HTTPException, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import FileResponse

from .. import jobs_manager
from ..db import transaction
from ..translation.export import export_translation
from ..translation.runner import _chunk_source, create_translation_job, resolve_flow_mode
from ..util import utc_now


router = APIRouter(prefix="/api/translations", tags=["translations"])


def _parse_job(row: dict) -> dict:
    for field in ("config", "counts", "glossary"):
        try:
            row[field] = json.loads(row.get(field) or ("{}" if field != "counts" else "{}"))
        except json.JSONDecodeError:
            pass
    return row


def _parse_chunk(row: dict) -> dict:
    for field in ("context_used", "retrieval", "consistency", "call_ids"):
        try:
            row[field] = json.loads(row.get(field) or ("[]" if field == "call_ids" else "{}"))
        except json.JSONDecodeError:
            row[field] = [] if field == "call_ids" else {}
    row["page_start_1based"] = int(row.get("page_start") or 0) + 1
    row["page_end_1based"] = int(row.get("page_end") or 0) + 1
    return row


@router.post("/estimate")
async def estimate(request: Request) -> dict:
    payload = await request.json()
    try:
        chunks = _chunk_source(
            payload["source_file_id"],
            payload.get("page_ranges"),
            int(payload.get("chunk_chars") or 1600),
        )
    except Exception as exc:
        raise HTTPException(400, str(exc)) from exc
    flow_mode = (payload.get("flow_mode") or "").strip()
    pack_id = payload.get("pack_id") or ""
    if pack_id:
        with transaction() as conn:
            pack = conn.execute("SELECT writer_key,flow_type FROM packs WHERE id=?", (pack_id,)).fetchone()
        if not pack:
            raise HTTPException(404, "风格包不存在。")
        try:
            flow_mode = resolve_flow_mode(dict(pack), {}, flow_mode)
        except RuntimeError as exc:
            raise HTTPException(400, str(exc)) from exc
    elif not flow_mode:
        flow_mode = "two_stage"
    stage1_calls = len(chunks) if flow_mode == "two_stage" else 0
    notes = {
        "two_stage": "两阶段流程：每个分块依次调用普通翻译模型和风格化翻译模型，可分别配置不同模型。",
        "direct_translation": "直接翻译流程：每个分块只调用一次风格化翻译模型，从原文直接形成作家风格译文。",
        "direct_zh": "中文直接风格迁移：每个分块只调用一次风格化翻译模型，不经过普通翻译阶段。",
    }
    return {
        "chunk_count": len(chunks),
        "flow_mode": flow_mode,
        "estimated_stage1_calls": stage1_calls,
        "estimated_stage2_calls": len(chunks),
        "estimated_total_calls": stage1_calls + len(chunks),
        "total_source_chars": sum(len(c["source_text"]) for c in chunks),
        "note": notes.get(flow_mode, "请检查翻译流程。"),
    }


@router.post("/jobs")
async def create_job(request: Request) -> dict:
    payload = await request.json()
    source_file_id = payload.get("source_file_id")
    pack_id = payload.get("pack_id")
    if not source_file_id or not pack_id:
        raise HTTPException(400, "请选择待翻译文献和已发布风格包。")
    with transaction() as conn:
        source = conn.execute("SELECT id,kind,status FROM files WHERE id=?", (source_file_id,)).fetchone()
        pack = conn.execute("SELECT id,status,writer_name,version FROM packs WHERE id=?", (pack_id,)).fetchone()
    if not source or source["kind"] != "source":
        raise HTTPException(400, "待翻译文献不存在或被错误标记为训练语料；请使用文献上传入口。")
    if not pack:
        raise HTTPException(404, "风格包不存在。")
    if pack["status"] != "published" and not payload.get("allow_candidate"):
        raise HTTPException(409, f"风格包当前状态为 {pack['status']}；正式翻译请使用已发布版本。候选包可在训练工作区评估。")
    try:
        job = create_translation_job(
            name=payload.get("name") or "",
            source_file_id=source_file_id,
            pack_id=pack_id,
            flow_mode=payload.get("flow_mode") or "",
            source_lang=payload.get("source_lang") or "auto",
            page_ranges=payload.get("page_ranges"),
            chunk_chars=int(payload.get("chunk_chars") or 1600),
            glossary=payload.get("glossary") or {},
            model_config_ids=payload.get("model_config_ids") or {},
            options={
                **(payload.get("options") or {}),
                "generation_mode": payload.get("generation_mode") or "faithful_translation",
            },
        )
    except Exception as exc:
        raise HTTPException(400, str(exc)) from exc
    return _parse_job(job)


@router.get("/jobs")
def list_jobs(limit: int = 100) -> dict:
    with transaction() as conn:
        rows = [dict(r) for r in conn.execute(
            "SELECT * FROM translation_jobs ORDER BY created_at DESC LIMIT ?", (min(500, limit),)
        ).fetchall()]
    return {"jobs": [_parse_job(row) for row in rows]}


@router.get("/jobs/{job_id}")
def job_detail(job_id: str, include_chunks: bool = True) -> dict:
    with transaction() as conn:
        row = conn.execute("SELECT * FROM translation_jobs WHERE id=?", (job_id,)).fetchone()
        if not row:
            raise HTTPException(404, "翻译任务不存在")
        job = _parse_job(dict(row))
        job["active_thread"] = jobs_manager.is_active(f"translation-{job_id}")
        if include_chunks:
            chunks = [_parse_chunk(dict(c)) for c in conn.execute(
                "SELECT * FROM translation_chunks WHERE job_id=? ORDER BY chunk_index", (job_id,)
            ).fetchall()]
            job["chunks"] = chunks
    return job


@router.post("/jobs/{job_id}/start")
def start_job(job_id: str) -> dict:
    with transaction() as conn:
        exists = conn.execute("SELECT id FROM translation_jobs WHERE id=?", (job_id,)).fetchone()
    if not exists:
        raise HTTPException(404, "翻译任务不存在")
    started = jobs_manager.start_translation(job_id)
    return {"started": started, "active": jobs_manager.is_active(f"translation-{job_id}")}


@router.post("/jobs/{job_id}/cancel")
def cancel_job(job_id: str) -> dict:
    with transaction() as conn:
        conn.execute(
            "UPDATE translation_jobs SET status='cancelling', updated_at=? WHERE id=?",
            (utc_now(), job_id),
        )
    return {"ok": True}


@router.put("/chunks/{chunk_id}")
async def edit_chunk(chunk_id: str, request: Request) -> dict:
    payload = await request.json()
    with transaction() as conn:
        row = conn.execute("SELECT * FROM translation_chunks WHERE id=?", (chunk_id,)).fetchone()
        if not row:
            raise HTTPException(404, "分块不存在")
        fields = {}
        for key in ("normal_text", "styled_text"):
            if key in payload:
                fields[key] = str(payload[key])
        consistency = json.loads(row["consistency"] or "{}")
        if payload.get("note"):
            consistency["human_note"] = str(payload["note"])
        if payload.get("edited_by_human", True) and fields:
            consistency["human_edited"] = True
        if fields:
            assignments = ", ".join(f"{key}=?" for key in fields)
            params = list(fields.values())
            params.append(json.dumps(consistency, ensure_ascii=False))
            params.append(utc_now())
            params.append(chunk_id)
            conn.execute(
                f"UPDATE translation_chunks SET {assignments}, consistency=?, status='completed', updated_at=? WHERE id=?",
                params,
            )
        updated = conn.execute("SELECT * FROM translation_chunks WHERE id=?", (chunk_id,)).fetchone()
    return _parse_chunk(dict(updated))


@router.put("/chunks/{chunk_id}/rating")
async def rate_chunk(chunk_id: str, request: Request) -> dict:
    payload = await request.json()
    with transaction() as conn:
        row = conn.execute("SELECT consistency FROM translation_chunks WHERE id=?", (chunk_id,)).fetchone()
        if not row:
            raise HTTPException(404, "分块不存在")
        consistency = json.loads(row["consistency"] or "{}")
        ratings = consistency.get("human_ratings") or []
        ratings.append({
            "reviewer": payload.get("reviewer") or "匿名评审",
            "scores": payload.get("scores") or {},
            "comment": payload.get("comment") or "",
            "created_at": utc_now(),
        })
        consistency["human_ratings"] = ratings[-20:]
        conn.execute("UPDATE translation_chunks SET consistency=?, updated_at=? WHERE id=?", (json.dumps(consistency, ensure_ascii=False), utc_now(), chunk_id))
    return {"ok": True, "consistency": consistency}


@router.post("/jobs/{job_id}/export")
async def export_job(job_id: str, request: Request) -> dict:
    payload = await request.json()
    fmt = (payload.get("format") or "txt").lower()
    options = payload.get("options") or {}
    try:
        result = await run_in_threadpool(export_translation, job_id, fmt, options)
    except FileNotFoundError as exc:
        raise HTTPException(404, str(exc)) from exc
    except Exception as exc:
        raise HTTPException(400, str(exc)) from exc
    result["download_url"] = f"/api/exports/{result['id']}/download"
    return result


@router.get("/exports/{export_id}/download")
def download_export(export_id: str) -> FileResponse:
    with transaction() as conn:
        row = conn.execute("SELECT * FROM exports WHERE id=?", (export_id,)).fetchone()
    if not row:
        raise HTTPException(404, "导出记录不存在")
    from pathlib import Path

    path = Path(row["path"])
    if not path.exists():
        raise HTTPException(404, "导出文件不存在")
    return FileResponse(path, filename=path.name)
