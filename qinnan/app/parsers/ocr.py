from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path


@dataclass
class OCRStatus:
    available: bool
    backend: str
    languages: list[str]
    message: str


def tesseract_languages(binary: str = "tesseract") -> list[str]:
    try:
        result = subprocess.run(
            [binary, "--list-langs"], capture_output=True, text=True, timeout=10
        )
        lines = (result.stdout or result.stderr).splitlines()[1:]
        return [line.strip() for line in lines if line.strip()]
    except Exception:
        return []


def ocr_status() -> OCRStatus:
    binary = shutil.which("tesseract")
    if binary:
        languages = tesseract_languages(binary)
        wanted = {"chi_tra", "chi_sim", "eng"}
        if any(lang in wanted for lang in languages):
            return OCRStatus(True, "tesseract_cli", languages, "本地 Tesseract OCR 可用；不会调用云端 OCR。")
        return OCRStatus(
            False,
            "tesseract_cli",
            languages,
            "已检测到 Tesseract，但缺少 chi_tra/chi_sim 中文语言包；请安装后重试本页 OCR。",
        )
    try:
        import rapidocr_onnxruntime  # noqa: F401

        return OCRStatus(True, "rapidocr_onnxruntime", [], "本地 RapidOCR 可用；不会调用云端 OCR。")
    except Exception:
        pass
    return OCRStatus(
        False,
        "none",
        [],
        "未检测到本地 OCR 引擎。可安装 tesseract-ocr 与 chi_tra/chi_sim，或在页面中人工录入/校对文本。",
    )


def _ocr_tesseract(image_path: Path, language_hint: str = "chi_tra+chi_sim+eng") -> str:
    languages = tesseract_languages()
    candidates = []
    if "chi_tra" in languages and "chi_sim" in languages:
        candidates.append("chi_tra+chi_sim+eng")
    elif "chi_tra" in languages:
        candidates.append("chi_tra+eng")
    elif "chi_sim" in languages:
        candidates.append("chi_sim+eng")
    elif languages:
        candidates.append("+".join(languages[:3]))
    candidates.append("eng")
    last_error = ""
    for lang in candidates:
        try:
            result = subprocess.run(
                ["tesseract", str(image_path), "stdout", "-l", lang, "--psm", "6"],
                capture_output=True,
                text=True,
                timeout=180,
            )
            if result.returncode == 0 and result.stdout.strip():
                return result.stdout.strip()
            last_error = (result.stderr or "OCR 无文本").strip()[:500]
        except subprocess.TimeoutExpired:
            last_error = "OCR 超时"
        except Exception as exc:  # pragma: no cover - environment dependent
            last_error = str(exc)
    raise RuntimeError(f"Tesseract OCR 失败：{last_error}")


def _ocr_rapid(image_path: Path) -> str:
    from rapidocr_onnxruntime import RapidOCR

    engine = RapidOCR()
    result, _ = engine(str(image_path))
    if not result:
        return ""
    lines = [str(item[1]).strip() for item in result if len(item) >= 2 and str(item[1]).strip()]
    return "\n".join(lines)


def ocr_image_bytes(image_bytes: bytes, suffix: str = ".png") -> str:
    status = ocr_status()
    if not status.available:
        raise RuntimeError(status.message)
    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as handle:
        handle.write(image_bytes)
        temp_path = Path(handle.name)
    try:
        if status.backend == "tesseract_cli":
            return _ocr_tesseract(temp_path)
        if status.backend == "rapidocr_onnxruntime":
            return _ocr_rapid(temp_path)
        raise RuntimeError(status.message)
    finally:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
