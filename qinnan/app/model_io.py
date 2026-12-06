from __future__ import annotations

import json
import re
from typing import Any


def extract_tag(text: str, tag: str) -> str:
    if not text:
        return ""
    pattern = re.compile(rf"<{tag}[^>]*>(.*?)</{tag}>", re.DOTALL | re.IGNORECASE)
    match = pattern.search(text)
    if match:
        return match.group(1).strip()
    return ""


def extract_translation(text: str, tags: list[str] | None = None) -> str:
    tags = tags or ["译文", "翻译", "现代中文", "translation", "output"]
    for tag in tags:
        value = extract_tag(text, tag)
        if value:
            return value.strip()
    # Some models wrap output in code fences.
    cleaned = re.sub(r"^```(?:html|xml|text|markdown)?\s*", "", text.strip())
    cleaned = re.sub(r"\s*```$", "", cleaned)
    return cleaned.strip()


def parse_json_loose(text: str) -> Any:
    if not text:
        raise ValueError("模型没有返回内容")
    cleaned = text.strip()
    fence = re.search(r"```(?:json)?\s*(.*?)```", cleaned, re.DOTALL | re.IGNORECASE)
    if fence:
        cleaned = fence.group(1).strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        start = cleaned.find("[")
        end = cleaned.rfind("]")
        if start >= 0 and end > start:
            candidate = cleaned[start : end + 1]
            try:
                return json.loads(candidate)
            except json.JSONDecodeError:
                pass
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start >= 0 and end > start:
            candidate = cleaned[start : end + 1]
            return json.loads(candidate)
        raise


def parse_glossary_block(text: str) -> list[dict[str, str]]:
    block = extract_tag(text, "术语") or extract_tag(text, "glossary")
    terms = []
    for line in block.splitlines():
        line = line.strip().lstrip("-•*")
        if not line:
            continue
        if "=" in line:
            source, target = line.split("=", 1)
        elif "：" in line:
            source, target = line.split("：", 1)
        elif ":" in line:
            source, target = line.split(":", 1)
        else:
            continue
        if source.strip() and target.strip():
            terms.append({"source": source.strip()[:120], "target": target.strip()[:120]})
    return terms
