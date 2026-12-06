from __future__ import annotations

import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

import fitz

from .detector import decode_text_bytes


W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
FRONT_MATTER_RE = re.compile(r"(目录|封面|出版说明|内容简介|版权|前言|序|跋|例言|题记|弁言|引言)")
VOLUME_RE = re.compile(r"(第[一二三四五六七八九十百零0-9]+[册卷集]|volume|vol\.)", re.I)


def _meaningful_len(text: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fffA-Za-z0-9]", text or ""))


def _toc_path_for_page(entries: list[dict], page_index: int) -> list[dict]:
    active: dict[int, dict] = {}
    for entry in entries:
        if entry["start_page"] > page_index:
            break
        level = int(entry.get("level", 1))
        active[level] = entry
        for deeper in [key for key in active if key > level]:
            active.pop(deeper, None)
    return [active[key] for key in sorted(active)]


def _work_and_chapter(path: list[dict]) -> tuple[str, str]:
    if not path:
        return "", ""
    titles = [re.sub(r"\s+", " ", item.get("title", "")).strip() for item in path]
    chapter = titles[-1]
    candidates = [
        title
        for title in titles
        if title and not VOLUME_RE.search(title) and not re.fullmatch(r"[\d\s]+", title)
    ]
    work = candidates[0] if candidates else titles[0]
    if FRONT_MATTER_RE.search(work) and len(candidates) > 1:
        work = candidates[1]
    return work[:180], chapter[:180]


def parse_text_document(path: Path) -> dict:
    raw = path.read_bytes()
    text = decode_text_bytes(raw)
    if text is None:
        raise ValueError("文本编码无法识别；请另存为 UTF-8 或 GB18030 后重试。")
    chunks = [chunk.strip() for chunk in text.replace("\r\n", "\n").split("\f")]
    pages = []
    for index, chunk in enumerate(chunks):
        if not chunk:
            continue
        pages.append(
            {
                "page_index": index,
                "text_layer": chunk,
                "chapter_title": "",
                "work_title": path.stem,
                "metadata": {"logical_page": True},
            }
        )
    if not pages:
        raise ValueError("文件中没有可提取的文本。")
    return {
        "page_count": len(pages),
        "pages": pages,
        "metadata": {"parser": "text", "encoding_detected": True},
    }


def _docx_paragraph_text(paragraph: ET.Element) -> tuple[str, str, bool]:
    texts: list[str] = []
    style = ""
    has_break = False
    style_node = paragraph.find(f".//{W_NS}pStyle")
    if style_node is not None:
        style = style_node.attrib.get(f"{W_NS}val", "")
    for node in paragraph.iter():
        if node.tag == f"{W_NS}t" and node.text:
            texts.append(node.text)
        elif node.tag == f"{W_NS}tab":
            texts.append("\t")
        elif node.tag in (f"{W_NS}br", f"{W_NS}lastRenderedPageBreak"):
            if node.attrib.get(f"{W_NS}type") == "page" or node.tag.endswith("lastRenderedPageBreak"):
                has_break = True
            elif node.tag == f"{W_NS}br":
                texts.append("\n")
    return "".join(texts).strip(), style, has_break


def parse_docx_document(path: Path) -> dict:
    try:
        with zipfile.ZipFile(path) as archive:
            xml_bytes = archive.read("word/document.xml")
    except KeyError as exc:
        raise ValueError("DOCX 内缺少 word/document.xml，可能是损坏或伪装文件。") from exc
    root = ET.fromstring(xml_bytes)
    body = root.find(f"{W_NS}body")
    if body is None:
        raise ValueError("DOCX 正文为空或结构不受支持。")

    page_texts: list[list[str]] = [[]]
    headings: list[dict] = []
    paragraph_count = 0
    for paragraph in body.iter(f"{W_NS}p"):
        text, style, page_break = _docx_paragraph_text(paragraph)
        if text:
            page_texts[-1].append(text)
            paragraph_count += 1
            if style.lower().startswith(("heading", "1", "2", "title")) or re.match(
                r"^(第[一二三四五六七八九十百零0-9]+[章节回卷]|序|跋|例言)", text
            ):
                headings.append({"page": len(page_texts) - 1, "title": text[:180], "style": style})
        if page_break:
            page_texts.append([])

    pages = []
    for index, paragraphs in enumerate(page_texts):
        text = "\n\n".join(paragraphs).strip()
        if not text:
            continue
        chapter = ""
        for heading in headings:
            if heading["page"] <= index:
                chapter = heading["title"]
            else:
                break
        pages.append(
            {
                "page_index": index,
                "text_layer": text,
                "chapter_title": chapter,
                "work_title": path.stem,
                "metadata": {"logical_docx_page": True, "paragraph_count": len(paragraphs)},
            }
        )
    if not pages:
        raise ValueError("DOCX 中没有可提取的段落文本；若为扫描图片版 DOCX，请先 OCR。")
    return {
        "page_count": len(pages),
        "pages": pages,
        "metadata": {"parser": "docx", "headings": headings[:500], "paragraph_count": paragraph_count},
    }


def parse_pdf_document(path: Path) -> dict:
    try:
        document = fitz.open(path)
    except Exception as exc:
        raise ValueError(f"无法打开 PDF：{exc}") from exc

    toc_entries = []
    try:
        for level, title, page_number in document.get_toc(simple=True):
            start_page = max(0, int(page_number) - 1)
            toc_entries.append(
                {"level": int(level), "title": (title or "").strip(), "start_page": start_page}
            )
    except Exception:
        toc_entries = []

    pages: list[dict] = []
    scanned_count = 0
    text_count = 0
    ocr_pending_count = 0
    for page_index in range(document.page_count):
        page = document.load_page(page_index)
        try:
            text = page.get_text("text", sort=True).strip()
        except Exception:
            text = ""
        image_count = len(page.get_images(full=True))
        drawings_count = len(page.get_drawings())
        meaningful = _meaningful_len(text)
        is_scanned = meaningful < 20 and (image_count > 0 or drawings_count > 20)
        path_titles = _toc_path_for_page(toc_entries, page_index)
        work_title, chapter_title = _work_and_chapter(path_titles)
        ocr_status = "not_needed"
        source_mode = "text"
        if is_scanned:
            scanned_count += 1
            ocr_pending_count += 1
            ocr_status = "pending"
            source_mode = "none"
        elif meaningful < 20:
            ocr_status = "review"
            source_mode = "text" if text else "none"
        else:
            text_count += 1
        blocks = []
        try:
            for block in page.get_text("blocks"):
                if len(block) >= 5 and block[4] and str(block[4]).strip():
                    blocks.append(
                        {
                            "x0": round(float(block[0]), 1),
                            "y0": round(float(block[1]), 1),
                            "text": str(block[4]).strip(),
                        }
                    )
        except Exception:
            blocks = []
        pages.append(
            {
                "page_index": page_index,
                "text_layer": text,
                "chapter_title": chapter_title,
                "work_title": work_title or path.stem,
                "ocr_status": ocr_status,
                "source_mode": source_mode,
                "metadata": {
                    "image_count": image_count,
                    "drawings_count": drawings_count,
                    "meaningful_chars": meaningful,
                    "toc_path": [item.get("title", "") for item in path_titles],
                    "width": round(page.rect.width, 1),
                    "height": round(page.rect.height, 1),
                    "blocks": blocks[:300],
                },
            }
        )
    document.close()

    if scanned_count and text_count:
        detected_type = "pdf_mixed"
    elif scanned_count and not text_count:
        detected_type = "pdf_scanned"
    else:
        detected_type = "pdf_text"
    return {
        "page_count": len(pages),
        "pages": pages,
        "detected_type": detected_type,
        "metadata": {
            "parser": "pymupdf",
            "toc": toc_entries[:1000],
            "scanned_pages": scanned_count,
            "text_pages": text_count,
            "ocr_pending_pages": ocr_pending_count,
        },
    }


def parse_document(path: str | Path, detected_type: str) -> dict:
    target = Path(path)
    if detected_type in {"txt", "markdown"}:
        return parse_text_document(target)
    if detected_type == "docx":
        return parse_docx_document(target)
    if detected_type in {"pdf", "pdf_text", "pdf_scanned", "pdf_mixed"}:
        return parse_pdf_document(target)
    if detected_type == "image":
        return {
            "page_count": 1,
            "pages": [
                {
                    "page_index": 0,
                    "text_layer": "",
                    "chapter_title": "",
                    "work_title": target.stem,
                    "ocr_status": "pending",
                    "source_mode": "none",
                    "metadata": {"image_only": True},
                }
            ],
            "detected_type": "image",
            "metadata": {"parser": "image"},
        }
    raise ValueError(f"暂不支持的文件类型：{detected_type}")
