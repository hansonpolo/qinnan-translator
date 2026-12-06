from __future__ import annotations

import json
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape
from typing import Any

from ..config import EXPORT_DIR
from ..db import transaction
from ..util import new_id, safe_filename, utc_now, write_text


def _load_translation(job_id: str) -> tuple[dict, list[dict]]:
    with transaction() as conn:
        job_row = conn.execute("SELECT * FROM translation_jobs WHERE id=?", (job_id,)).fetchone()
        if not job_row:
            raise FileNotFoundError(job_id)
        chunk_rows = conn.execute(
            "SELECT * FROM translation_chunks WHERE job_id=? ORDER BY chunk_index", (job_id,)
        ).fetchall()
        file_row = conn.execute(
            "SELECT original_name FROM files WHERE id=?", (job_row["source_file_id"],)
        ).fetchone()
    job = dict(job_row)
    job["original_name"] = file_row["original_name"] if file_row else "source"
    chunks = [dict(row) for row in chunk_rows]
    return job, chunks


def _page_label(chunk: dict) -> str:
    try:
        start = int(chunk.get("page_start") or 0) + 1
        end = int(chunk.get("page_end") or 0) + 1
        return f"第{start}页" if start == end else f"第{start}-{end}页"
    except (TypeError, ValueError):
        return ""


def render_text(job: dict, chunks: list[dict], options: dict, fmt: str) -> str:
    include_source = options.get("include_source", False)
    include_normal = options.get("include_normal", True)
    include_styled = options.get("include_styled", True)
    include_metadata = options.get("include_metadata", True)
    lines = []
    title = f"{job.get('name') or '翻译导出'}（{job.get('writer_name') or ''} {job.get('pack_version') or ''}）"
    if fmt == "markdown":
        lines.append(f"# {title}")
    else:
        lines.append(title)
        lines.append("=" * max(10, min(60, len(title) * 2)))
    if include_metadata:
        meta = [
            ("任务 ID", job.get("id")),
            ("源文件", job.get("original_name")),
            ("风格包", f"{job.get('pack_key')}@{job.get('pack_version')}"),
            ("流程", job.get("flow_type")),
            ("导出时间", utc_now()),
            ("说明", "风格译文由用户配置的模型与指定风格包生成；导出内容可能包含人工修订。"),
        ]
        if fmt == "markdown":
            lines.extend(["", "## 任务元数据"])
            lines.extend(f"- {key}：{value}" for key, value in meta)
        else:
            lines.extend(["", "[任务元数据]"])
            lines.extend(f"{key}：{value}" for key, value in meta)
    current_chapter = None
    for chunk in chunks:
        if chunk.get("status") != "completed" and not (chunk.get("styled_text") or chunk.get("normal_text")):
            continue
        chapter = chunk.get("chapter") or "正文"
        if chapter != current_chapter:
            current_chapter = chapter
            lines.extend(["", ("## " + chapter) if fmt == "markdown" else f"\n【{chapter}】"])
        page = _page_label(chunk)
        if page and options.get("include_page_markers", True):
            lines.append(f"<!-- {page} -->" if fmt == "markdown" else f"［{page}］")
        if include_source and chunk.get("source_text"):
            label = "原文"
            if fmt == "markdown":
                lines.extend(["", f"### {label}", "", chunk["source_text"].strip()])
            else:
                lines.extend(["", f"【{label}】", chunk["source_text"].strip()])
        if include_normal and chunk.get("normal_text"):
            label = "普通中文"
            if fmt == "markdown":
                lines.extend(["", f"### {label}", "", chunk["normal_text"].strip()])
            else:
                lines.extend(["", f"【{label}】", chunk["normal_text"].strip()])
        if include_styled and chunk.get("styled_text"):
            label = "风格译文"
            if fmt == "markdown":
                lines.extend(["", f"### {label}", "", chunk["styled_text"].strip()])
            else:
                lines.extend(["", f"【{label}】", chunk["styled_text"].strip()])
        if not include_styled and not include_normal and include_source:
            pass
    return "\n".join(lines).replace("\n\n\n", "\n\n") + "\n"


def _docx_paragraph(text: str, *, heading: int = 0) -> str:
    text = escape(text or "")
    if heading:
        size = {1: 32, 2: 28, 3: 24}.get(heading, 22)
        ppr = f'<w:pPr><w:spacing w:before="240" w:after="120"/></w:pPr>'
        rpr = f'<w:rPr><w:b/><w:sz w:val="{size}"/><w:szCs w:val="{size}"/><w:rFonts w:eastAsia="SimSun"/></w:rPr>'
    else:
        ppr = '<w:pPr><w:spacing w:line="360" w:lineRule="auto"/><w:ind w:firstLineChars="200" w:firstLine="480"/></w:pPr>'
        rpr = '<w:rPr><w:sz w:val="22"/><w:szCs w:val="22"/><w:rFonts w:eastAsia="SimSun"/></w:rPr>'
    runs = []
    for line_index, line in enumerate(text.split("\n")):
        if line_index:
            runs.append("<w:br/>")
        runs.append(f'<w:t xml:space="preserve">{line}</w:t>')
    return f"<w:p>{ppr}<w:r>{rpr}{''.join(runs)}</w:r></w:p>"


def render_docx(job: dict, chunks: list[dict], options: dict) -> bytes:
    body = []
    body.append(_docx_paragraph(f"{job.get('name') or '翻译导出'}", heading=1))
    if options.get("include_metadata", True):
        body.append(_docx_paragraph(
            f"源文件：{job.get('original_name')}；风格包：{job.get('pack_key')}@{job.get('pack_version')}；导出时间：{utc_now()}",
            heading=3,
        ))
    current_chapter = None
    for chunk in chunks:
        if not (chunk.get("styled_text") or chunk.get("normal_text") or chunk.get("source_text")):
            continue
        chapter = chunk.get("chapter") or "正文"
        if chapter != current_chapter:
            current_chapter = chapter
            body.append(_docx_paragraph(chapter, heading=2))
        if options.get("include_page_markers", True):
            body.append(_docx_paragraph(_page_label(chunk), heading=3))
        if options.get("include_source", False) and chunk.get("source_text"):
            body.append(_docx_paragraph("原文", heading=3))
            body.append(_docx_paragraph(chunk["source_text"]))
        if options.get("include_normal", True) and chunk.get("normal_text"):
            body.append(_docx_paragraph("普通中文", heading=3))
            body.append(_docx_paragraph(chunk["normal_text"]))
        if options.get("include_styled", True) and chunk.get("styled_text"):
            body.append(_docx_paragraph("风格译文", heading=3))
            body.append(_docx_paragraph(chunk["styled_text"]))
    document = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        f"<w:body>{''.join(body)}<w:sectPr><w:pgSz w:w=\"11906\" w:h=\"16838\"/>"
        '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440"/></w:sectPr></w:body></w:document>'
    )
    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
        "</Types>"
    )
    rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
        "</Relationships>"
    )
    import io

    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml", content_types)
        archive.writestr("_rels/.rels", rels)
        archive.writestr("word/document.xml", document)
    return buffer.getvalue()


def export_translation(job_id: str, fmt: str = "txt", options: dict[str, bool] | None = None) -> dict[str, Any]:
    options = options or {}
    options.setdefault("include_styled", True)
    options.setdefault("include_normal", True)
    options.setdefault("include_source", False)
    options.setdefault("include_metadata", True)
    options.setdefault("include_page_markers", True)
    job, chunks = _load_translation(job_id)
    base = safe_filename(Path(job.get("original_name") or "translation").stem + f"_{job.get('pack_key','pack')}_{job_id[:8]}")
    export_id = new_id("exp")
    if fmt == "json":
        payload = {
            "job": {k: job.get(k) for k in ("id", "name", "pack_id", "pack_key", "pack_version", "writer_name", "flow_type", "created_at")},
            "options": options,
            "chunks": chunks,
        }
        path = EXPORT_DIR / f"{base}.json"
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    elif fmt == "docx":
        path = EXPORT_DIR / f"{base}.docx"
        path.write_bytes(render_docx(job, chunks, options))
    elif fmt == "markdown" or fmt == "md":
        path = EXPORT_DIR / f"{base}.md"
        write_text(path, render_text(job, chunks, options, "markdown"))
        fmt = "markdown"
    else:
        path = EXPORT_DIR / f"{base}.txt"
        write_text(path, render_text(job, chunks, options, "txt"))
        fmt = "txt"
    with transaction() as conn:
        conn.execute(
            "INSERT INTO exports(id,job_type,job_id,format,options,path,created_at) VALUES(?,?,?,?,?,?,?)",
            (export_id, "translation", job_id, fmt, json.dumps(options, ensure_ascii=False), str(path), utc_now()),
        )
    return {"id": export_id, "path": str(path), "filename": path.name, "format": fmt}
