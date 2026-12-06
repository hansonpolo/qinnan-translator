from __future__ import annotations

import zipfile
from pathlib import Path


TEXT_EXTENSIONS = {".txt", ".text", ".md", ".markdown"}
DOCX_EXTENSIONS = {".docx"}
PDF_EXTENSIONS = {".pdf"}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp", ".webp"}


class UnsupportedFormatError(ValueError):
    pass


def detect_kind(path: str | Path, original_name: str = "") -> tuple[str, str]:
    """Detect container/type from bytes; return (detected_type, extension)."""
    target = Path(path)
    extension = Path(original_name or target.name).suffix.lower()
    if target.stat().st_size == 0:
        raise UnsupportedFormatError("文件为空（0 字节），请检查导出或上传过程。")

    with target.open("rb") as handle:
        header = handle.read(16)

    if header.startswith(b"%PDF-"):
        return "pdf", extension or ".pdf"
    if header.startswith(b"PK\x03\x04") or header.startswith(b"PK\x05\x06"):
        try:
            with zipfile.ZipFile(target) as archive:
                names = set(archive.namelist())
            if "word/document.xml" in names:
                return "docx", extension or ".docx"
            return "zip_unsupported", extension or ".zip"
        except zipfile.BadZipFile:
            return "corrupt_zip", extension or ".zip"
    if header.startswith(b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"):
        return "ole_legacy", extension or ".doc"
    if header.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image", extension or ".png"
    if header[:3] == b"\xff\xd8\xff":
        return "image", extension or ".jpg"
    if header[:4] in (b"II*\x00", b"MM\x00*"):
        return "image", extension or ".tif"
    if header[:4] == b"RIFF" and header[8:12] == b"WEBP":
        return "image", extension or ".webp"

    raw = target.read_bytes()
    text = decode_text_bytes(raw)
    if text is not None and text.strip():
        if extension in {".md", ".markdown"}:
            return "markdown", extension
        return "txt", extension or ".txt"
    if extension in PDF_EXTENSIONS:
        return "pdf_corrupt", extension
    if extension in DOCX_EXTENSIONS:
        return "docx_corrupt", extension
    raise UnsupportedFormatError(
        "无法根据文件头或文本编码识别文件。首版支持 TXT/Markdown/DOCX/文本型或扫描型 PDF；"
        "旧版 .doc 请另存为 .docx，其他格式可先转换后上传。"
    )


def decode_text_bytes(raw: bytes) -> str | None:
    for encoding in ("utf-8-sig", "utf-8", "gb18030", "big5", "utf-16", "utf-16le", "utf-16be"):
        try:
            text = raw.decode(encoding)
        except (UnicodeDecodeError, LookupError):
            continue
        if not text:
            continue
        replacement_ratio = text.count("\ufffd") / max(1, len(text))
        control_count = sum(1 for char in text[:5000] if ord(char) < 9 or 13 < ord(char) < 32)
        if replacement_ratio < 0.01 and control_count < max(5, len(text[:5000]) * 0.02):
            return text.replace("\x00", "")
    return None
