from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Callable

import fitz

from ..config import ORIGINAL_DIR
from ..db import transaction
from ..util import (
    new_id,
    page_in_ranges,
    parse_page_ranges,
    sha256_bytes,
    utc_now,
    write_json,
)
from .cleaner import segment_pages
from .detector import UnsupportedFormatError, detect_kind
from .document_parser import parse_document
from .ocr import ocr_image_bytes, ocr_status


def _file_row(file_id: str) -> dict[str, Any] | None:
    with transaction() as conn:
        row = conn.execute("SELECT * FROM files WHERE id=?", (file_id,)).fetchone()
        return dict(row) if row else None


def create_file(
    *,
    filename: str,
    data: bytes,
    kind: str,
    source_note: str = "",
) -> dict[str, Any]:
    if kind not in {"source", "corpus"}:
        raise ValueError("文件用途必须是 source（待翻译文献）或 corpus（训练语料）。")
    if not data:
        raise UnsupportedFormatError("文件为空（0 字节）。")
    digest = sha256_bytes(data)
    safe_name = Path(filename or "unnamed").name
    extension = Path(safe_name).suffix.lower()
    storage_path = ORIGINAL_DIR / f"{digest}{extension}"
    if not storage_path.exists():
        storage_path.write_bytes(data)

    file_id = new_id("file")
    now = utc_now()
    duplicate = None
    with transaction() as conn:
        duplicate_row = conn.execute(
            "SELECT id, original_name FROM files WHERE sha256=? AND kind=? AND excluded=0 ORDER BY created_at ASC LIMIT 1",
            (digest, kind),
        ).fetchone()
        if duplicate_row:
            duplicate = duplicate_row["id"]
        try:
            detected_type, detected_ext = detect_kind(storage_path, safe_name)
            if detected_type in {"ole_legacy", "zip_unsupported", "pdf_corrupt", "docx_corrupt"}:
                messages = {
                    "ole_legacy": "检测到旧版 Office 二进制格式（.doc/.xls/.ppt）；请用 Word/LibreOffice 另存为 .docx 后上传。",
                    "zip_unsupported": "检测到 ZIP 容器但不是 DOCX；首版支持 TXT/Markdown/DOCX/PDF/图片。",
                    "pdf_corrupt": "PDF 文件头存在但文件已损坏或无法解析；请重新导出或修复后上传。",
                    "docx_corrupt": "DOCX 容器缺少必要内容，可能已损坏或为伪装文件。",
                }
                raise UnsupportedFormatError(messages.get(detected_type, "不支持或已损坏的文件格式。"))
        except UnsupportedFormatError as exc:
            conn.execute(
                """INSERT INTO files(id,kind,original_name,storage_path,sha256,detected_type,ext,size_bytes,
                   status,error,metadata,duplicate_of,created_at,updated_at)
                   VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (
                    file_id,
                    kind,
                    safe_name,
                    str(storage_path),
                    digest,
                    "unsupported",
                    extension,
                    len(data),
                    "failed",
                    str(exc),
                    json.dumps({"source_note": source_note}, ensure_ascii=False),
                    duplicate or "",
                    now,
                    now,
                ),
            )
            raise
        metadata = {"source_note": source_note, "detected_extension": detected_ext}
        conn.execute(
            """INSERT INTO files(id,kind,original_name,storage_path,sha256,detected_type,ext,size_bytes,
               status,metadata,duplicate_of,created_at,updated_at)
               VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                file_id,
                kind,
                safe_name,
                str(storage_path),
                digest,
                detected_type,
                detected_ext,
                len(data),
                "uploaded" if detected_type not in {"pdf", "image"} else "uploaded",
                json.dumps(metadata, ensure_ascii=False),
                duplicate or "",
                now,
                now,
            ),
        )
    row = _file_row(file_id)
    assert row
    return row


def _existing_pages(conn, file_id: str) -> dict[int, dict[str, Any]]:
    rows = conn.execute("SELECT * FROM pages WHERE file_id=?", (file_id,)).fetchall()
    return {int(row["page_index"]): dict(row) for row in rows}


def process_file(file_id: str) -> dict[str, Any]:
    row = _file_row(file_id)
    if not row:
        raise FileNotFoundError(file_id)
    path = Path(row["storage_path"])
    now = utc_now()
    with transaction() as conn:
        conn.execute(
            "UPDATE files SET status='parsing', error='', updated_at=? WHERE id=?",
            (now, file_id),
        )
    try:
        parsed = parse_document(path, row["detected_type"])
        parsed_pages = parsed.get("pages", [])
        detected_type = parsed.get("detected_type") or row["detected_type"]
        original_stem = Path(row["original_name"]).stem
        display_stem = re.sub(r"^\d+_[A-Za-z0-9]+_", "", original_stem)
        if detected_type in {"txt", "markdown", "docx"}:
            for parsed_page in parsed_pages:
                parsed_page["work_title"] = display_stem
        existing = {}
        with transaction() as conn:
            existing = _existing_pages(conn, file_id)
            for page in parsed_pages:
                index = int(page["page_index"])
                old = existing.get(index, {})
                manual_text = old.get("manual_text", "") or ""
                ocr_text = old.get("ocr_text", "") or ""
                if manual_text:
                    source_mode = "manual"
                    ocr_status = "manually_corrected"
                elif ocr_text:
                    source_mode = "ocr"
                    ocr_status = old.get("ocr_status") or "ocr_done"
                else:
                    source_mode = page.get("source_mode", "text")
                    ocr_status = page.get("ocr_status", "not_needed")
                metadata = page.get("metadata") or {}
                if old.get("metadata"):
                    try:
                        old_meta = json.loads(old["metadata"])
                        if isinstance(old_meta, dict):
                            old_meta.update({k: v for k, v in metadata.items() if k != "blocks"})
                            metadata = old_meta
                    except json.JSONDecodeError:
                        pass
                conn.execute(
                    """INSERT INTO pages(file_id,page_index,page_label,text_layer,ocr_text,manual_text,
                       source_mode,ocr_status,chapter_title,work_title,metadata,updated_at)
                       VALUES(?,?,?,?,?,?,?,?,?,?,?,?)
                       ON CONFLICT(file_id,page_index) DO UPDATE SET
                         page_label=excluded.page_label,
                         text_layer=excluded.text_layer,
                         chapter_title=excluded.chapter_title,
                         work_title=excluded.work_title,
                         metadata=excluded.metadata,
                         updated_at=excluded.updated_at""",
                    (
                        file_id,
                        index,
                        str(index + 1),
                        page.get("text_layer", ""),
                        ocr_text,
                        manual_text,
                        source_mode,
                        ocr_status,
                        page.get("chapter_title", ""),
                        page.get("work_title", ""),
                        json.dumps(metadata, ensure_ascii=False),
                        utc_now(),
                    ),
                )

        with transaction() as conn:
            page_rows = [dict(r) for r in conn.execute(
                "SELECT * FROM pages WHERE file_id=? ORDER BY page_index", (file_id,)
            ).fetchall()]

        segment_inputs = []
        for page in page_rows:
            metadata = {}
            try:
                metadata = json.loads(page.get("metadata") or "{}")
            except json.JSONDecodeError:
                metadata = {}
            segment_inputs.append(
                {
                    "page_index": page["page_index"],
                    "text_layer": page.get("text_layer") or "",
                    "ocr_text": page.get("ocr_text") or "",
                    "manual_text": page.get("manual_text") or "",
                    "chapter_title": page.get("chapter_title") or "",
                    "work_title": page.get("work_title") or "",
                    "source_mode": page.get("source_mode") or "text",
                    "metadata": metadata,
                }
            )
        segments, report = segment_pages(
            segment_inputs, file_id, fallback_work_title=Path(row["original_name"]).stem
        )

        with transaction() as conn:
            conn.execute("DELETE FROM segments WHERE file_id=?", (file_id,))
            for index, segment in enumerate(segments):
                segment_id = new_id("seg")
                conn.execute(
                    """INSERT INTO segments(id,file_id,work_id,work_title,chapter,page_start,page_end,
                       para_index,text_raw,text_clean,content_class,scene_tags,include,exclude_reason,
                       fingerprint,metadata,created_at)
                       VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (
                        segment_id,
                        file_id,
                        segment["work_id"],
                        segment["work_title"],
                        segment["chapter"],
                        segment["page_start"],
                        segment["page_end"],
                        segment.get("para_index", index),
                        segment["text_raw"],
                        segment["text_clean"],
                        segment["content_class"],
                        json.dumps(segment.get("scene_tags", []), ensure_ascii=False),
                        int(segment.get("include", 0)),
                        segment.get("exclude_reason", ""),
                        segment["fingerprint"],
                        json.dumps(segment.get("metadata", {}), ensure_ascii=False),
                        utc_now(),
                    ),
                )
            metadata = json.loads(row.get("metadata") or "{}")
            if isinstance(metadata, str):
                metadata = {}
            metadata.update(parsed.get("metadata") or {})
            metadata["segmentation_report"] = report
            missing_ocr = conn.execute(
                "SELECT COUNT(*) AS c FROM pages WHERE file_id=? AND COALESCE(TRIM(text_layer),'')='' AND COALESCE(TRIM(ocr_text),'')='' AND COALESCE(TRIM(manual_text),'')=''",
                (file_id,),
            ).fetchone()["c"]
            failed_ocr = conn.execute(
                "SELECT COUNT(*) AS c FROM pages WHERE file_id=? AND ocr_status IN ('failed','unavailable')",
                (file_id,),
            ).fetchone()["c"]
            if missing_ocr and detected_type in {"pdf_scanned", "pdf_mixed", "image"}:
                status = "needs_ocr"
            elif failed_ocr:
                status = "ocr_partial_failed"
            else:
                status = "ready"
            conn.execute(
                """UPDATE files SET page_count=?, detected_type=?, status=?, error='', metadata=?, updated_at=?
                   WHERE id=?""",
                (
                    parsed.get("page_count", len(page_rows)),
                    detected_type,
                    status,
                    json.dumps(metadata, ensure_ascii=False),
                    utc_now(),
                    file_id,
                ),
            )
        updated = _file_row(file_id)
        assert updated
        return updated
    except Exception as exc:
        message = str(exc)[:2000]
        with transaction() as conn:
            conn.execute(
                "UPDATE files SET status='failed', error=?, updated_at=? WHERE id=?",
                (message, utc_now(), file_id),
            )
        raise


def save_manual_page(file_id: str, page_index: int, text: str) -> dict[str, Any]:
    with transaction() as conn:
        exists = conn.execute(
            "SELECT 1 FROM pages WHERE file_id=? AND page_index=?", (file_id, page_index)
        ).fetchone()
        if not exists:
            raise FileNotFoundError("页码不存在")
        conn.execute(
            """UPDATE pages SET manual_text=?, source_mode='manual', ocr_status='manually_corrected', updated_at=?
               WHERE file_id=? AND page_index=?""",
            (text, utc_now(), file_id, page_index),
        )
    return process_file(file_id)


def ocr_file_pages(
    file_id: str,
    ranges: list[list[int]] | None = None,
    only_missing: bool = True,
    progress_callback: Callable[[int, int, str], None] | None = None,
) -> dict[str, Any]:
    row = _file_row(file_id)
    if not row:
        raise FileNotFoundError(file_id)
    status = ocr_status()
    if not status.available:
        with transaction() as conn:
            conn.execute(
                "UPDATE files SET status='needs_ocr', error=?, updated_at=? WHERE id=?",
                (status.message, utc_now(), file_id),
            )
        raise RuntimeError(status.message)

    page_count = int(row["page_count"] or 0)
    if not page_count and row["detected_type"] == "image":
        page_count = 1
    selected = parse_page_ranges(ranges, max(1, page_count))
    with transaction() as conn:
        pages = [dict(r) for r in conn.execute(
            "SELECT * FROM pages WHERE file_id=? ORDER BY page_index", (file_id,)
        ).fetchall()]
    if not pages and row["detected_type"] == "image":
        # Ensure a page row exists before OCR.
        process_file(file_id)
        with transaction() as conn:
            pages = [dict(r) for r in conn.execute(
                "SELECT * FROM pages WHERE file_id=? ORDER BY page_index", (file_id,)
            ).fetchall()]

    targets = []
    for page in pages:
        index = int(page["page_index"])
        if not page_in_ranges(index, selected):
            continue
        has_text = bool((page.get("manual_text") or page.get("ocr_text") or page.get("text_layer") or "").strip())
        if only_missing and has_text:
            continue
        targets.append(page)

    results = {"requested": len(targets), "succeeded": 0, "failed": 0, "failures": []}
    path = Path(row["storage_path"])
    document = None
    if path.suffix.lower() == ".pdf":
        document = fitz.open(path)
    try:
        for position, page in enumerate(targets):
            index = int(page["page_index"])
            try:
                if document is not None:
                    pdf_page = document.load_page(index)
                    pixmap = pdf_page.get_pixmap(dpi=300, alpha=False)
                    image_bytes = pixmap.tobytes("png")
                else:
                    image_bytes = path.read_bytes()
                text = ocr_image_bytes(image_bytes, ".png")
                if not text.strip():
                    raise RuntimeError("OCR 未识别到文本，可改用人工校订。")
                with transaction() as conn:
                    conn.execute(
                        """UPDATE pages SET ocr_text=?, source_mode='ocr', ocr_status='ocr_done', updated_at=?
                           WHERE file_id=? AND page_index=?""",
                        (text, utc_now(), file_id, index),
                    )
                results["succeeded"] += 1
                if progress_callback:
                    progress_callback(position + 1, len(targets), f"第 {index + 1} 页 OCR 完成")
            except Exception as exc:
                message = str(exc)[:1000]
                with transaction() as conn:
                    conn.execute(
                        "UPDATE pages SET ocr_status='failed', metadata=json_set(COALESCE(metadata,'{}'), '$.ocr_error', ?), updated_at=? WHERE file_id=? AND page_index=?",
                        (message, utc_now(), file_id, index),
                    )
                results["failed"] += 1
                results["failures"].append({"page": index + 1, "error": message})
                if progress_callback:
                    progress_callback(position + 1, len(targets), f"第 {index + 1} 页 OCR 失败：{message[:120]}")
    finally:
        if document is not None:
            document.close()

    processed = process_file(file_id)
    results["file_status"] = processed["status"]
    return results


def update_segment_review(segment_id: str, *, include: int | None = None, content_class: str | None = None,
                          scene_tags: list[str] | None = None, exclude_reason: str | None = None) -> dict:
    with transaction() as conn:
        row = conn.execute("SELECT * FROM segments WHERE id=?", (segment_id,)).fetchone()
        if not row:
            raise FileNotFoundError(segment_id)
        metadata = json.loads(row["metadata"] or "{}")
        metadata["user_reviewed"] = True
        fields = []
        params: list[Any] = []
        if include is not None:
            fields.append("include=?")
            params.append(int(include))
        if content_class is not None:
            fields.append("content_class=?")
            params.append(content_class)
        if scene_tags is not None:
            fields.append("scene_tags=?")
            params.append(json.dumps(scene_tags, ensure_ascii=False))
        if exclude_reason is not None:
            fields.append("exclude_reason=?")
            params.append(exclude_reason)
        fields.append("metadata=?")
        params.append(json.dumps(metadata, ensure_ascii=False))
        params.append(segment_id)
        conn.execute(f"UPDATE segments SET {', '.join(fields)} WHERE id=?", params)
        updated = conn.execute("SELECT * FROM segments WHERE id=?", (segment_id,)).fetchone()
        return dict(updated)
