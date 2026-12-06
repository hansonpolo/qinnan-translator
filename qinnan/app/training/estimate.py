from __future__ import annotations

import math
from typing import Any

from ..db import transaction
from ..providers.client import get_config
from ..util import parse_page_ranges, page_in_ranges


def _ceil_div(value: float, divisor: float) -> int:
    return max(0, math.ceil(value / max(1, divisor)))


def estimate_training(file_ids: list[str], scopes: dict[str, Any] | None = None, config: dict[str, Any] | None = None) -> dict[str, Any]:
    config = config or {}
    scopes = scopes or {}
    if not file_ids:
        raise ValueError("请至少选择一个训练语料文件。")
    chunk_chars = int(config.get("pair_chunk_chars") or 900)
    batch_size = int(config.get("rule_batch_size") or 20)
    ratios = config.get("split_ratios") or {"train": 0.7, "val": 0.15, "test": 0.15}

    total_chars = 0
    included_chars = 0
    segment_count = 0
    included_segments = 0
    file_summaries = []
    ocr_pages = 0
    total_pages = 0
    works = set()

    with transaction() as conn:
        for file_id in file_ids:
            file_row = conn.execute("SELECT * FROM files WHERE id=? AND kind='corpus'", (file_id,)).fetchone()
            if not file_row:
                continue
            file_row = dict(file_row)
            scope = scopes.get(file_id) or {}
            page_count = int(file_row.get("page_count") or 0) or 10**9
            ranges = parse_page_ranges(scope.get("page_ranges"), page_count)
            segments = [dict(row) for row in conn.execute(
                "SELECT * FROM segments WHERE file_id=? ORDER BY page_start, para_index", (file_id,)
            ).fetchall()]
            file_chars = 0
            file_included = 0
            for segment in segments:
                start = int(segment.get("page_start") or 0)
                end = int(segment.get("page_end") or start)
                if not any(page_in_ranges(page, ranges) for page in range(start, end + 1)):
                    continue
                length = len(segment.get("clean_text") or "")
                file_chars += length
                segment_count += 1
                works.add(segment.get("work_title") or file_row.get("original_name"))
                if int(segment.get("include") or 0) == 1 or (
                    config.get("include_auxiliary") and segment.get("content_class") == "preface_letter"
                ):
                    file_included += length
                    included_segments += 1
            pages = conn.execute(
                "SELECT COUNT(*) AS c, SUM(CASE WHEN source_mode IN ('ocr','manual') OR ocr_status IN ('pending','failed','unavailable') THEN 1 ELSE 0 END) AS a FROM pages WHERE file_id=?",
                (file_id,),
            ).fetchone()
            page_total = int(pages["c"] or 0)
            page_anomaly = int(pages["a"] or 0)
            total_pages += page_total
            ocr_pages += page_anomaly
            total_chars += file_chars
            included_chars += file_included
            file_summaries.append({
                "file_id": file_id,
                "name": file_row.get("original_name"),
                "chars": file_chars,
                "included_chars": file_included,
                "segments": len(segments),
                "status": file_row.get("status"),
                "duplicate_of": file_row.get("duplicate_of"),
                "ocr_anomaly_pages": page_anomaly,
            })

    chunks = _ceil_div(included_chars, chunk_chars)
    train_chunks = _ceil_div(included_chars * float(ratios.get("train", 0.7)), chunk_chars)
    val_cases = min(int(config.get("validation_case_limit") or 12), max(1, _ceil_div(included_chars * float(ratios.get("val", 0.15)), chunk_chars)))
    test_cases = min(int(config.get("final_case_limit") or 30), max(1, _ceil_div(included_chars * float(ratios.get("test", 0.15)), chunk_chars)))
    transcription_calls = train_chunks
    rule_calls = _ceil_div(train_chunks, batch_size)
    embedding_calls = _ceil_div(train_chunks, 64)
    validation_calls = val_cases * 4  # transcription + bare + generic + pack; plain baseline reuses transcription
    final_calls = test_cases * 4
    total_calls = transcription_calls + rule_calls + embedding_calls + validation_calls + final_calls

    configured = {}
    for role in ("normal_translation", "modern_transcription", "style_analysis", "stylistic_translation", "evaluation", "embedding"):
        row = get_config(role=role)
        configured[role] = bool(row and row.get("base_url") and row.get("model"))
    missing_generative = [
        role for role in ("modern_transcription", "style_analysis", "stylistic_translation")
        if not configured.get(role)
    ]

    input_tokens_low = int(included_chars * 1.1 + train_chunks * 1200)
    input_tokens_high = int(included_chars * 2.0 + train_chunks * 2500 + (val_cases + test_cases) * 5000)
    output_tokens_low = int((train_chunks + val_cases * 3 + test_cases * 3) * included_chars / max(1, chunks) * 0.9)
    output_tokens_high = int((train_chunks + val_cases * 3 + test_cases * 3) * chunk_chars * 1.4)
    cost = None
    price_in = price_out = None
    style_config = get_config(role="stylistic_translation") or {}
    try:
        extra = style_config.get("extra_params") if isinstance(style_config.get("extra_params"), dict) else {}
        price_in = float(extra.get("input_price_per_1m") or 0) or None
        price_out = float(extra.get("output_price_per_1m") or 0) or None
    except Exception:
        pass
    if price_in and price_out:
        cost = {
            "low": round(input_tokens_low / 1_000_000 * price_in + output_tokens_low / 1_000_000 * price_out, 2),
            "high": round(input_tokens_high / 1_000_000 * price_in + output_tokens_high / 1_000_000 * price_out, 2),
            "currency": "按配置中的 input_price_per_1m/output_price_per_1m 计算；未配置价格时不估算金额。",
        }

    warnings = []
    if included_chars < 30000:
        warnings.append("有效语料少于约 3 万字：通常只适合试验，风格包将标记低置信度。")
    elif included_chars > 500000:
        warnings.append("语料超过约 50 万字：请优先检查版本、OCR、文类、时期和作品覆盖是否均衡，而非单纯增加数量。")
    if len(works) < 3:
        warnings.append("可识别作品少于 3 部：将降级为非连续章节划分，并标注泄漏与题材过拟合风险。")
    if ocr_pages:
        warnings.append(f"约 {ocr_pages}/{total_pages or '?'} 页存在 OCR/人工文本或 OCR 异常记录；训练前请抽检质量。")
    if missing_generative:
        warnings.append("尚未配置角色：" + "、".join(missing_generative) + "。未配置时只能完成本地解析/统计，或在用户显式启用后使用低质量本地降级。")
    if any(f.get("duplicate_of") for f in file_summaries):
        warnings.append("存在重复文件；请确认是否为同一版本重复导入。")
    warnings.append("大规模转写、规则提取和评估会产生多次 API 调用；最终测试应在风格包冻结后只运行一次。")

    return {
        "files": file_summaries,
        "total_chars": total_chars,
        "included_chars": included_chars,
        "segments": segment_count,
        "included_segments": included_segments,
        "estimated_chunks": chunks,
        "estimated_calls": {
            "transcription": transcription_calls,
            "rule_extraction_batches": rule_calls,
            "embedding_batches": embedding_calls,
            "validation": validation_calls,
            "final_test": final_calls,
            "total": total_calls,
        },
        "estimated_tokens": {
            "input_low": input_tokens_low,
            "input_high": input_tokens_high,
            "output_low": output_tokens_low,
            "output_high": output_tokens_high,
            "note": "中文 token 数因服务商分词器而异；此处仅为长度/调用量风险估算，不是计费承诺。",
        },
        "estimated_cost": cost,
        "configured_roles": configured,
        "works": sorted(works),
        "warnings": warnings,
    }
