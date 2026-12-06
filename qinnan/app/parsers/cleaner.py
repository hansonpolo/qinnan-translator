from __future__ import annotations

import hashlib
import re
from collections import Counter, defaultdict
from statistics import median
from typing import Any

from ..util import fingerprint_text, normalize_text


HEADING_RE = re.compile(
    r"^\s*(?:第\s*[一二三四五六七八九十百千零0-9]+\s*[章节回卷篇部]|"
    r"卷\s*[一二三四五六七八九十百千零0-9]+|"
    r"[一二三四五六七八九十]+\s*[、.．]|"
    r"(?:序|叙|跋|例言|引言|前言|后记|题记|弁言|目录|出版说明|楔子|引子))[^\n]{0,60}$"
)
PAGE_NUMBER_RE = re.compile(r"^\s*(?:[·•\-—–_]*\s*)?(?:第\s*[一二三四五六七八九十百千零0-9]+\s*[页頁]?|\d{1,5})\s*(?:[·•\-—–_]*)\s*$")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")

SCENE_LEXICON = {
    "对话": ["“", "”", "「", "」", "曰", "说道", "问道", "答道", "笑道", "喝道", "低语", "回答"],
    "心理": ["心", "思", "念", "意", "欲", "觉", "悔", "恨", "惧", "恐", "忖", "暗想", "寻思", "知道", "以为"],
    "动作": ["起", "行", "走", "执", "持", "拔", "上", "下", "入", "出", "立", "坐", "顾", "握", "奔", "趋", "揖", "拜"],
    "景物": ["山", "水", "风", "月", "日", "云", "树", "花", "鸟", "春", "秋", "雪", "霞", "林", "溪", "天", "雨"],
    "抒情": ["悲", "哀", "怨", "泪", "魂", "梦", "相思", "情", "愁", "痛", "怜", "叹"],
    "幽默": ["笑", "嗤", "滑稽", "谑", "嘲", "诙", "谐"],
    "议论": ["呜呼", "嗟夫", "论曰", "吾观", "窃谓", "可知", "盖闻", "总之", "由此观之", "是以"],
}


def line_key(line: str) -> str:
    return re.sub(r"[\s\W_0-9a-zA-Z]+", "", line or "")


def is_heading_line(line: str, chapter_title: str = "") -> bool:
    stripped = (line or "").strip()
    if not stripped or len(stripped) > 60:
        return False
    if HEADING_RE.match(stripped):
        return True
    if chapter_title and stripped == chapter_title.strip() and len(stripped) <= 40:
        return True
    return False


def detect_boilerplate(pages: list[dict[str, Any]]) -> tuple[set[str], list[dict[str, Any]]]:
    position_counts: dict[str, set[int]] = defaultdict(set)
    examples: dict[str, str] = {}
    for page in pages:
        lines = [line.strip() for line in (page.get("text") or "").splitlines() if line.strip()]
        candidates = lines[:3] + lines[-3:]
        for line in candidates:
            if len(line) > 80 or PAGE_NUMBER_RE.match(line):
                continue
            key = line_key(line)
            if len(key) < 2:
                continue
            position_counts[key].add(int(page.get("page_index", 0)))
            examples.setdefault(key, line)
    threshold = max(3, int(len(pages) * 0.2))
    boilerplate = {
        examples[key]
        for key, page_set in position_counts.items()
        if len(page_set) >= threshold
    }
    logs = [
        {"action": "remove_running_header_footer", "reason": "在多页首末行重复出现", "text": text[:120]}
        for text in sorted(boilerplate)
    ]
    return boilerplate, logs


def clean_inline(text: str) -> str:
    text = normalize_text(text)
    text = text.replace("\u3000", " ")
    text = re.sub(r"[\u200b\u200c\u200d\ufeff]", "", text)
    text = re.sub(r"(?<=[\u4e00-\u9fff])[ \t]+(?=[\u4e00-\u9fff])", "", text)
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def _page_lines(page: dict[str, Any]) -> list[dict[str, Any]]:
    metadata = page.get("metadata") or {}
    blocks = metadata.get("blocks") if isinstance(metadata, dict) else None
    lines: list[dict[str, Any]] = []
    if blocks:
        for block in blocks:
            base_x = float(block.get("x0", 0) or 0)
            for raw_line in str(block.get("text", "")).splitlines():
                line = raw_line.strip()
                if line:
                    lines.append({"text": line, "x0": base_x, "has_layout": True})
    else:
        for raw_line in (page.get("text") or "").splitlines():
            stripped = raw_line.strip()
            if stripped:
                leading = len(raw_line) - len(raw_line.lstrip(" \t\u3000"))
                lines.append({"text": stripped, "x0": None, "leading": leading, "has_layout": False})
    return lines


def classify_content(text: str, chapter: str = "", work: str = "") -> tuple[str, str, bool]:
    chapter = chapter or ""
    heading_like = len(text) <= 50 and is_heading_line(text, chapter)
    note_start = bool(re.match(r"^\s*(?:【\d+】|\[\d+\]|注\s*[:：]|编者注|校记)", text))
    if re.search(r"(出版说明|编者|编辑说明|校记|整理说明|注释|注解|目录|内容提要|版权页)", chapter):
        return "editorial_note", "章节/版式元数据显示为出版、编辑或注释文字", heading_like
    if note_start:
        return "editorial_note", "段落以注释/编号标记开头", heading_like
    if re.search(r"(钱[锺钟]书|研究|评论|评述|导读|赏析|考证|论文|学报)", chapter):
        return "criticism", "章节元数据显示为后世研究或评论", heading_like
    if re.search(r"(序|叙|跋|例言|引言|前言|题记|弁言|后记|书信|函札|奏议)", chapter):
        return "preface_letter", "作家序跋、例言或书信等辅助文本", heading_like
    if heading_like:
        return "heading", "章节标题或版式标题", True
    if len(CJK_RE.findall(text)) < 12 and not re.search(r"[。！？…]", text):
        return "unknown", "文本过短或缺少完整句式，类型不确定", heading_like
    return "body", "", heading_like


def ocr_damage_reason(text: str) -> str:
    """Return a non-empty reason for segments that should not silently enter core samples."""
    if not text:
        return ""
    box_count = text.count("□")
    explicit_note = bool(re.search(r"不可辨|无法辨|字迹不清|殊模糊|原文此处为□|此[二数]?字[^。\n]{0,16}模糊", text))
    if box_count >= 1 or explicit_note:
        return "含 OCR 缺字框或模糊/不可辨注记；需人工校订后再纳入核心风格样本"
    return ""


def tag_scenes(text: str) -> list[str]:
    scores: dict[str, int] = {}
    for scene, keywords in SCENE_LEXICON.items():
        score = sum(text.count(keyword) for keyword in keywords)
        if score:
            scores[scene] = score
    if not scores:
        return ["叙述"]
    ordered = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    tags = [name for name, score in ordered if score > 0][:3]
    if not tags:
        tags = ["叙述"]
    if "叙述" not in tags and len(tags) < 3:
        tags.append("叙述")
    return tags


def work_identity(work_title: str, file_id: str) -> str:
    title = re.sub(r"\s+", "", (work_title or "").strip()) or f"file-{file_id}"
    digest = hashlib.sha1(title.encode("utf-8")).hexdigest()[:10]
    return f"w_{digest}"


def segment_pages(
    pages: list[dict[str, Any]],
    file_id: str,
    fallback_work_title: str = "",
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Turn effective page text into traceable paragraphs with conservative cleaning."""
    page_inputs = []
    for page in pages:
        text = page.get("manual_text") or page.get("ocr_text") or page.get("text_layer") or ""
        page_inputs.append({**page, "text": text})

    boilerplate, boilerplate_logs = detect_boilerplate(page_inputs)
    boilerplate_keys = {line_key(item) for item in boilerplate}
    logs: list[dict[str, Any]] = list(boilerplate_logs)
    segments: list[dict[str, Any]] = []

    all_layout_x = [
        line["x0"]
        for page in page_inputs
        for line in _page_lines(page)
        if line.get("x0") is not None and len(line["text"]) >= 12
    ]
    base_x = float(median(all_layout_x)) if all_layout_x else None
    indent_x = (base_x + 12.0) if base_x is not None else None

    current: dict[str, Any] | None = None
    seen_paragraph_keys: dict[str, int] = {}
    raw_chars = 0
    clean_chars = 0
    removed_page_numbers = 0

    def flush() -> None:
        nonlocal current
        if not current:
            return
        raw_text = clean_inline(current["parts_raw"])
        text = clean_inline("".join(current["parts"]))
        if len(CJK_RE.findall(text)) + len(re.findall(r"[A-Za-z0-9]", text)) < 4:
            current = None
            return
        chapter = current.get("chapter", "")
        work_title = current.get("work_title") or fallback_work_title or "未命名作品"
        content_class, class_reason, is_heading = classify_content(text, chapter, work_title)
        scene_tags = tag_scenes(text) if content_class in {"body", "preface_letter", "unknown"} else []
        fingerprint = fingerprint_text(text)
        repeat_count = seen_paragraph_keys.get(fingerprint, 0) + 1
        seen_paragraph_keys[fingerprint] = repeat_count
        include = 1 if content_class == "body" and not is_heading else 0
        exclude_reason = ""
        damage_reason = ocr_damage_reason(text)
        if damage_reason and content_class == "body":
            content_class = "ocr_damaged"
            include = 0
            exclude_reason = damage_reason
        if not include:
            if content_class == "ocr_damaged":
                pass
            elif content_class == "heading":
                exclude_reason = "标题/短行，默认不进入核心风格样本"
            elif content_class == "preface_letter":
                exclude_reason = "作家序跋/例言/书信等辅助文本；需人工确认后可作为辅助证据"
            elif content_class == "editorial_note":
                exclude_reason = "编辑、注释或出版文字；默认排除"
            elif content_class == "criticism":
                exclude_reason = "后世研究评论；默认排除"
            else:
                exclude_reason = class_reason or "类型不确定；默认不进入核心样本"
        elif repeat_count > 1:
            exclude_reason = f"与本文件第 {repeat_count - 1} 次出现的段落完全重复；请确认是否为复沓或 OCR 重复"
            # Keep included but flag in metadata; do not silently delete legitimate refrains.
        segment = {
            "work_id": work_identity(work_title, file_id),
            "work_title": work_title[:180],
            "chapter": (chapter or "")[:180],
            "page_start": current["page_start"],
            "page_end": current["page_end"],
            "para_index": current["para_index"],
            "text_raw": raw_text[:20000],
            "text_clean": text[:20000],
            "content_class": content_class,
            "scene_tags": scene_tags,
            "include": include,
            "exclude_reason": exclude_reason,
            "fingerprint": fingerprint,
            "metadata": {
                "is_heading": is_heading,
                "classification_reason": class_reason,
                "repeat_count_in_file": repeat_count,
                "source_mode": current.get("source_mode", "text"),
                "toc_path": current.get("toc_path", []),
                "layout": current.get("layout", ""),
            },
        }
        segments.append(segment)
        current = None

    para_index = 0
    for page in page_inputs:
        page_index = int(page.get("page_index", 0))
        chapter = page.get("chapter_title") or ""
        work_title = page.get("work_title") or fallback_work_title or ""
        source_mode = page.get("source_mode") or ("manual" if page.get("manual_text") else "text")
        toc_path = ((page.get("metadata") or {}).get("toc_path") or []) if isinstance(page.get("metadata"), dict) else []
        lines = _page_lines(page)
        if not lines and (page.get("text") or "").strip():
            lines = [
                {"text": line.strip(), "x0": None, "leading": 0, "has_layout": False}
                for line in (page.get("text") or "").splitlines()
                if line.strip()
            ]
        for line_info in lines:
            line = line_info["text"].strip()
            raw_chars += len(line)
            if PAGE_NUMBER_RE.match(line):
                removed_page_numbers += 1
                logs.append({"page": page_index + 1, "action": "remove_page_number", "text": line[:80]})
                continue
            if line_key(line) in boilerplate_keys:
                logs.append({"page": page_index + 1, "action": "remove_running_header_footer", "text": line[:120]})
                continue
            if is_heading_line(line, chapter):
                flush()
                para_index += 1
                heading_class, reason, _ = classify_content(line, chapter, work_title)
                segments.append(
                    {
                        "work_id": work_identity(work_title, file_id),
                        "work_title": work_title[:180],
                        "chapter": (chapter or line)[:180],
                        "page_start": page_index,
                        "page_end": page_index,
                        "para_index": para_index,
                        "text_raw": line,
                        "text_clean": clean_inline(line),
                        "content_class": "heading" if heading_class != "editorial_note" else "editorial_note",
                        "scene_tags": [],
                        "include": 0,
                        "exclude_reason": "标题/目录行，默认不进入核心风格样本",
                        "fingerprint": fingerprint_text(line),
                        "metadata": {"is_heading": True, "classification_reason": reason, "source_mode": source_mode, "toc_path": toc_path},
                    }
                )
                continue

            starts_new = False
            if line_info.get("has_layout") and indent_x is not None:
                starts_new = float(line_info.get("x0") or 0) >= indent_x
            elif line_info.get("leading", 0) >= 2:
                starts_new = True
            elif not line_info.get("has_layout"):
                # Plain text fallback: blank-line paragraph boundaries are handled by pre-split blocks.
                starts_new = bool(line_info.get("paragraph_start"))

            chapter_changed = bool(current and current.get("chapter") and chapter and current.get("chapter") != chapter)
            if chapter_changed:
                flush()
            if current is None:
                para_index += 1
                current = {
                    "page_start": page_index,
                    "page_end": page_index,
                    "chapter": chapter,
                    "work_title": work_title,
                    "source_mode": source_mode,
                    "toc_path": toc_path,
                    "parts": [line],
                    "parts_raw": line,
                    "para_index": para_index,
                    "layout": "blocks" if line_info.get("has_layout") else "text",
                }
            elif starts_new:
                flush()
                para_index += 1
                current = {
                    "page_start": page_index,
                    "page_end": page_index,
                    "chapter": chapter,
                    "work_title": work_title,
                    "source_mode": source_mode,
                    "toc_path": toc_path,
                    "parts": [line],
                    "parts_raw": line,
                    "para_index": para_index,
                    "layout": "blocks" if line_info.get("has_layout") else "text",
                }
            else:
                # Join visual wrapped lines without inserting spaces between CJK characters.
                previous = current["parts"][-1] if current["parts"] else ""
                joiner = "" if previous and CJK_RE.search(previous[-1]) and CJK_RE.search(line[0]) else ""
                if previous.endswith("-") and re.search(r"[A-Za-z]$", previous[:-1]):
                    current["parts"][-1] = previous[:-1]
                    joiner = ""
                current["parts"].append(joiner + line)
                current["parts_raw"] += "\n" + line
                current["page_end"] = page_index
                if chapter:
                    current["chapter"] = chapter
                if work_title:
                    current["work_title"] = work_title
        # Do not flush at page boundary: unindented first line may continue a paragraph.
    flush()

    # For plain-text paragraph blocks, _page_lines currently loses blank-line boundaries.
    # Re-segment non-layout documents by blank lines to avoid joining all paragraphs.
    if not any((page.get("metadata") or {}).get("blocks") for page in page_inputs if isinstance(page.get("metadata"), dict)):
        segments = _segment_plain_text(page_inputs, file_id, fallback_work_title, boilerplate_keys)

    for segment in segments:
        clean_chars += len(segment.get("text_clean", ""))

    class_counts = Counter(item["content_class"] for item in segments)
    included = [item for item in segments if item["include"]]
    report = {
        "page_count": len(pages),
        "raw_chars": raw_chars,
        "clean_chars": clean_chars,
        "segment_count": len(segments),
        "included_segment_count": len(included),
        "included_chars": sum(len(item["text_clean"]) for item in included),
        "class_counts": dict(class_counts),
        "removed_page_numbers": removed_page_numbers,
        "boilerplate_line_types": len(boilerplate),
        "cleaning_log_count": len(logs),
        "cleaning_log_preview": logs[:200],
        "possible_duplicate_segments": sum(1 for item in segments if (item.get("metadata") or {}).get("repeat_count_in_file", 1) > 1),
    }
    return segments, report


def _segment_plain_text(
    pages: list[dict[str, Any]],
    file_id: str,
    fallback_work_title: str,
    boilerplate_keys: set[str],
) -> list[dict[str, Any]]:
    segments: list[dict[str, Any]] = []
    para_index = 0
    seen: dict[str, int] = {}
    markdown_work_title = ""
    for page in pages:
        text = page.get("text") or ""
        current_chapter = page.get("chapter_title") or ""
        work_title = markdown_work_title or page.get("work_title") or fallback_work_title or "未命名作品"
        for block in re.split(r"\n\s*\n+|\r\n\s*\r\n+", text):
            chapter = current_chapter
            lines = [line.strip() for line in block.splitlines() if line.strip()]
            lines = [line for line in lines if not PAGE_NUMBER_RE.match(line) and line_key(line) not in boilerplate_keys]
            if not lines:
                continue
            markdown_heading_match = re.match(r"^(#{1,6})\s+(.+?)\s*#*$", lines[0]) if len(lines) == 1 else None
            markdown_level = len(markdown_heading_match.group(1)) if markdown_heading_match else 0
            if markdown_heading_match:
                heading_text = markdown_heading_match.group(2).strip()
                if markdown_level == 1 and not markdown_work_title:
                    markdown_work_title = heading_text
                    work_title = heading_text
                else:
                    current_chapter = heading_text
                    chapter = heading_text
            joined_parts: list[str] = []
            for line in lines:
                line = re.sub(r"^#{1,6}\s+", "", line).strip()
                if joined_parts:
                    previous = joined_parts[-1]
                    joiner = "" if CJK_RE.search(previous[-1]) and CJK_RE.search(line[0]) else " "
                    joined_parts[-1] = previous + joiner + line
                else:
                    joined_parts.append(line)
            joined = clean_inline("".join(joined_parts))
            if (markdown_heading_match or is_heading_line(joined, chapter)) and len(joined) <= 100:
                content_class = "heading"
                include = 0
                reason = "标题/目录行"
                tags = []
                heading_title = markdown_heading_match.group(2).strip() if markdown_heading_match else joined
                current_chapter = heading_title
                if markdown_level == 1 and not markdown_work_title:
                    markdown_work_title = heading_title
                    work_title = heading_title
            else:
                content_class, reason, _ = classify_content(joined, chapter, work_title)
                tags = tag_scenes(joined) if content_class in {"body", "preface_letter", "unknown"} else []
                include = 1 if content_class == "body" else 0
                reason = reason or ("" if include else "非作家正文，默认排除")
                damage_reason = ocr_damage_reason(joined)
                if damage_reason and content_class == "body":
                    content_class = "ocr_damaged"
                    include = 0
                    reason = damage_reason
            para_index += 1
            fingerprint = fingerprint_text(joined)
            repeat = seen.get(fingerprint, 0) + 1
            seen[fingerprint] = repeat
            segments.append(
                {
                    "work_id": work_identity(work_title, file_id),
                    "work_title": (markdown_work_title or work_title)[:180],
                    "chapter": (current_chapter or "")[:180],
                    "page_start": int(page.get("page_index", 0)),
                    "page_end": int(page.get("page_index", 0)),
                    "para_index": para_index,
                    "text_raw": block.strip()[:20000],
                    "text_clean": joined[:20000],
                    "content_class": content_class,
                    "scene_tags": tags,
                    "include": include,
                    "exclude_reason": reason,
                    "fingerprint": fingerprint,
                    "metadata": {
                        "repeat_count_in_file": repeat,
                        "source_mode": page.get("source_mode", "text"),
                        "toc_path": (page.get("metadata") or {}).get("toc_path", []) if isinstance(page.get("metadata"), dict) else [],
                        "plain_text": True,
                    },
                }
            )
    return segments
