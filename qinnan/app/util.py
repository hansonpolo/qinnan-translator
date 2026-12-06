from __future__ import annotations

import hashlib
import json
import re
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def new_id(prefix: str = "") -> str:
    value = uuid.uuid4().hex
    return f"{prefix}_{value}" if prefix else value


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fingerprint_text(text: str) -> str:
    normalized = re.sub(r"\s+", "", text or "")
    normalized = re.sub(
        r"[，。！？；：、“”‘’\"'（）()【】\[\]《》〈〉…—\-·.,!?;:]",
        "",
        normalized,
    )
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def normalize_text(text: str) -> str:
    return (text or "").replace("\r\n", "\n").replace("\r", "\n").replace("\ufeff", "").strip()


def read_json(path: str | Path, default: Any = None) -> Any:
    target = Path(path)
    if not target.exists():
        return default
    return json.loads(target.read_text(encoding="utf-8"))


def write_json(path: str | Path, data: Any) -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_suffix(target.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    tmp.replace(target)
    return target


def write_text(path: str | Path, text: str) -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_suffix(target.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(target)
    return target


def json_dumps(data: Any) -> str:
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"), default=str)


def json_loads(value: str | None, default: Any = None) -> Any:
    if value is None or value == "":
        return {} if default is None else default
    try:
        return json.loads(value)
    except Exception:
        return {} if default is None else default


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def chunk_list(items: list[Any], size: int) -> Iterable[list[Any]]:
    for index in range(0, len(items), size):
        yield items[index : index + size]


_SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9_\-]{8,}"),
    re.compile(r"(?i)(api[_-]?key\s*[=:]\s*)([^\s&\"']+)"),
    re.compile(r"(?i)(authorization\s*[:=]\s*bearer\s+)([^\s\"']+)"),
    re.compile(r"(?i)(bearer\s+)([A-Za-z0-9._\-]{12,})"),
]


def redact_secrets(text: str | None, known_keys: Iterable[str] = ()) -> str:
    if text is None:
        return ""
    output = str(text)
    for key in known_keys:
        if key and len(key) >= 6:
            output = output.replace(key, "***REDACTED_KEY***")
    output = _SECRET_PATTERNS[0].sub("sk-***REDACTED***", output)
    output = _SECRET_PATTERNS[1].sub(r"\1***REDACTED***", output)
    output = _SECRET_PATTERNS[2].sub(r"\1***REDACTED***", output)
    output = _SECRET_PATTERNS[3].sub(r"\1***REDACTED***", output)
    return output


def safe_filename(name: str, default: str = "export") -> str:
    name = Path(name or default).name
    name = re.sub(r"[\x00-\x1f<>\"/\\|?*]+", "_", name)
    name = name.strip(" .") or default
    return name[:160]


def parse_page_ranges(ranges: list[list[int]] | None, max_page: int) -> list[tuple[int, int]]:
    """Convert user-facing 1-based inclusive ranges to 0-based ranges."""
    if max_page <= 0:
        return []
    if not ranges:
        return [(0, max_page - 1)]
    result: list[tuple[int, int]] = []
    for item in ranges:
        if not item or len(item) != 2:
            continue
        try:
            start, end = int(item[0]), int(item[1])
        except (TypeError, ValueError):
            continue
        if start > end:
            start, end = end, start
        start_index = max(0, start - 1)
        end_index = min(max_page - 1, end - 1)
        if start_index <= end_index:
            result.append((start_index, end_index))
    return result or [(0, max_page - 1)]


def page_in_ranges(page_index: int, ranges: list[tuple[int, int]]) -> bool:
    return any(start <= page_index <= end for start, end in ranges)


class Timer:
    def __init__(self) -> None:
        self.started = time.monotonic()

    def elapsed_ms(self) -> int:
        return int((time.monotonic() - self.started) * 1000)
