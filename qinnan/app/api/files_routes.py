from __future__ import annotations

import json
from urllib.parse import unquote

from fastapi import APIRouter, HTTPException, Request
from fastapi.concurrency import run_in_threadpool

from .. import config, jobs_manager
from ..db import transaction
from ..parsers.detector import UnsupportedFormatError
from ..parsers.ocr import ocr_status
from ..parsers.service import create_file, save_manual_page, update_segment_review
from ..util import utc_now


router = APIRouter(prefix="/api/files", tags=["files"])


def _parse_json_field(row: dict, field: str, default):
    try:
        value = json.loads(row.get(field) or json.dumps(default, ensure_ascii=False))
        return value
    except json.JSONDecodeError:
        return default


def serialize_file(row: dict) -> dict:
    row = dict(row)
    row["metadata"] = _parse_json_field(row, "metadata", {})
    return row


@router.post("/upload")
async def upload_file(request: Request, kind: str = "source") -> dict:
    if kind not in {"source", "corpus"}:
        raise HTTPException(400, "上传类型必须是 source（待翻译文献）或 corpus（训练语料）。两类文件必须分开上传。")
    filename = request.headers.get("x-filename") or request.query_params.get("filename") or "未命名文件"
    filename = unquote(filename)
    data = await request.body()
    if len(data) > config.MAX_UPLOAD_BYTES:
        raise HTTPException(413, f"文件超过大小上限 {config.MAX_UPLOAD_BYTES} 字节；可通过 QINNAN_MAX_UPLOAD_BYTES 调整。")
    try:
        row = create_file(filename=filename, data=data, kind=kind)
    except UnsupportedFormatError as exc:
        raise HTTPException(415, str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc
    jobs_manager.start_file_parse(row["id"])
    return serialize_file(row)


@router.get("")
def list_files(kind: str = "") -> dict:
    sql = "SELECT * FROM files WHERE 1=1"
    params: list = []
    if kind:
        if kind not in {"source", "corpus"}:
            raise HTTPException(400, "kind 必须是 source 或 corpus")
        sql += " AND kind=?"
        params.append(kind)
    sql += " ORDER BY created_at DESC"
    with transaction() as conn:
        rows = [serialize_file(dict(r)) for r in conn.execute(sql, params).fetchall()]
        for row in rows:
            counts = conn.execute(
                "SELECT COUNT(*) AS c, SUM(include) AS included FROM segments WHERE file_id=?",
                (row["id"],),
            ).fetchone()
            row["segment_count"] = counts["c"] or 0
            row["included_segment_count"] = counts["included"] or 0
    return {"files": rows}


@router.get("/ocr-status")
def get_ocr_status() -> dict:
    status = ocr_status()
    return {
        "available": status.available,
        "backend": status.backend,
        "languages": status.languages,
        "message": status.message,
        "privacy": "OCR 仅使用本机引擎；系统不会借 OCR 名义调用云端生成服务。",
    }


@router.get("/{file_id}")
def file_detail(file_id: str) -> dict:
    with transaction() as conn:
        row = conn.execute("SELECT * FROM files WHERE id=?", (file_id,)).fetchone()
        if not row:
            raise HTTPException(404, "文件不存在")
        result = serialize_file(dict(row))
        pages = conn.execute(
            """SELECT page_index, page_label, source_mode, ocr_status, chapter_title, work_title,
                      length(text_layer) AS text_layer_length, length(ocr_text) AS ocr_text_length,
                      length(manual_text) AS manual_text_length, updated_at
               FROM pages WHERE file_id=? ORDER BY page_index""",
            (file_id,),
        ).fetchall()
        result["pages"] = [dict(p) for p in pages]
        class_rows = conn.execute(
            "SELECT content_class, include, COUNT(*) AS count FROM segments WHERE file_id=? GROUP BY content_class, include",
            (file_id,),
        ).fetchall()
        result["class_summary"] = [dict(r) for r in class_rows]
    return result


@router.get("/{file_id}/pages/{page_number_1based}")
def get_page(file_id: str, page_number_1based: int) -> dict:
    with transaction() as conn:
        row = conn.execute(
            "SELECT * FROM pages WHERE file_id=? AND page_index=?", (file_id, page_number_1based - 1)
        ).fetchone()
        if not row:
            raise HTTPException(404, "页码不存在（页码从 1 开始）。")
        result = dict(row)
        result["metadata"] = _parse_json_field(result, "metadata", {})
        result["effective_text"] = result.get("manual_text") or result.get("ocr_text") or result.get("text_layer") or ""
    return result


@router.post("/{file_id}/parse")
def reparse(file_id: str) -> dict:
    with transaction() as conn:
        exists = conn.execute("SELECT id FROM files WHERE id=?", (file_id,)).fetchone()
    if not exists:
        raise HTTPException(404, "文件不存在")
    started = jobs_manager.start_file_parse(file_id)
    return {"ok": True, "started": started, "message": "已在后台重新提取文本并分段。" if started else "该文件正在处理中。"}


@router.post("/{file_id}/ocr")
async def ocr_pages(file_id: str, request: Request) -> dict:
    payload = await request.json()
    status = ocr_status()
    if not status.available:
        raise HTTPException(400, status.message)
    with transaction() as conn:
        exists = conn.execute("SELECT id FROM files WHERE id=?", (file_id,)).fetchone()
    if not exists:
        raise HTTPException(404, "文件不存在")
    started = jobs_manager.start_ocr(file_id, payload.get("page_ranges"), bool(payload.get("only_missing", True)))
    return {"ok": True, "started": started, "message": "本地 OCR 已在后台开始，可轮询文件状态和页码。" if started else "OCR 任务正在运行。"}


@router.put("/{file_id}/pages/{page_index_1based}")
async def edit_page(file_id: str, page_index_1based: int, request: Request) -> dict:
    payload = await request.json()
    text = payload.get("text")
    if text is None:
        raise HTTPException(400, "缺少 text")
    try:
        # API uses 1-based page numbers for humans; DB stores 0-based.
        result = await run_in_threadpool(save_manual_page, file_id, page_index_1based - 1, str(text))
    except FileNotFoundError as exc:
        raise HTTPException(404, str(exc)) from exc
    except Exception as exc:
        raise HTTPException(400, str(exc)) from exc
    return serialize_file(result)


@router.patch("/segments/{segment_id}")
async def review_segment(segment_id: str, request: Request) -> dict:
    payload = await request.json()
    try:
        result = update_segment_review(
            segment_id,
            include=payload.get("include"),
            content_class=payload.get("content_class"),
            scene_tags=payload.get("scene_tags"),
            exclude_reason=payload.get("exclude_reason"),
        )
    except FileNotFoundError as exc:
        raise HTTPException(404, str(exc)) from exc
    return result


@router.post("/{file_id}/exclude")
async def exclude_file(file_id: str, request: Request) -> dict:
    payload = await request.json()
    excluded = 1 if payload.get("excluded", True) else 0
    reason = str(payload.get("reason") or ("用户从训练选择中排除" if excluded else "用户恢复文件"))
    with transaction() as conn:
        conn.execute(
            "UPDATE files SET excluded=?, exclude_reason=?, updated_at=? WHERE id=?",
            (excluded, reason, utc_now(), file_id),
        )
        row = conn.execute("SELECT * FROM files WHERE id=?", (file_id,)).fetchone()
    if not row:
        raise HTTPException(404, "文件不存在")
    return serialize_file(dict(row))
