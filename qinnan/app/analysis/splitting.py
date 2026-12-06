from __future__ import annotations

import hashlib
import re
from collections import defaultdict
from typing import Any

from ..util import fingerprint_text, new_id, utc_now


DEFAULT_RATIOS = {"train": 0.70, "val": 0.15, "test": 0.15}


def _char_count(segment: dict[str, Any]) -> int:
    return len(re.findall(r"[\u4e00-\u9fffA-Za-z0-9]", segment.get("clean_text") or ""))


def _unit_fingerprint(segments: list[dict[str, Any]]) -> str:
    digest = hashlib.sha256()
    for segment in sorted(segments, key=lambda s: (int(s.get("page_start", 0) or 0), int(s.get("para_index", 0) or 0), s.get("id", ""))):
        digest.update((segment.get("fingerprint") or fingerprint_text(segment.get("clean_text") or "")).encode())
    return digest.hexdigest()


def build_units(segments: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], str]:
    """Build whole-work units when possible; otherwise non-contiguous chapter/page-block units."""
    eligible = [s for s in segments if int(s.get("include", 0) or 0) == 1 and (s.get("clean_text") or "").strip()]
    works: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for segment in eligible:
        key = segment.get("work_id") or segment.get("work_title") or segment.get("file_id")
        works[key].append(segment)

    if len(works) >= 3:
        units = []
        for work_id, items in works.items():
            items = sorted(items, key=lambda s: (int(s.get("page_start", 0) or 0), int(s.get("para_index", 0) or 0)))
            first = items[0]
            units.append(
                {
                    "unit_type": "work",
                    "work_id": work_id,
                    "work_title": first.get("work_title", ""),
                    "chapter": "",
                    "file_id": first.get("file_id", ""),
                    "page_start": min(int(s.get("page_start", 0) or 0) for s in items),
                    "page_end": max(int(s.get("page_end", 0) or 0) for s in items),
                    "segments": items,
                    "char_count": sum(_char_count(s) for s in items),
                    "fingerprint": _unit_fingerprint(items),
                    "limitation": "",
                }
            )
        return sorted(units, key=lambda u: (-u["char_count"], u["work_title"])), "work"

    # Fallback: chapter units; missing chapters become page/paragraph blocks.
    chapter_groups: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for segment in eligible:
        work_id = segment.get("work_id") or segment.get("work_title") or segment.get("file_id")
        chapter = (segment.get("chapter") or "").strip()
        if not chapter:
            page = int(segment.get("page_start", 0) or 0)
            block = page // 8
            chapter = f"未分章页码块 {block + 1}"
        chapter_groups[(work_id, chapter)].append(segment)

    units = []
    for (work_id, chapter), items in chapter_groups.items():
        items = sorted(items, key=lambda s: (int(s.get("page_start", 0) or 0), int(s.get("para_index", 0) or 0)))
        # Split very long chapters into ordered blocks so allocation can be non-contiguous.
        blocks: list[list[dict]] = []
        current: list[dict] = []
        current_chars = 0
        for item in items:
            size = _char_count(item)
            if current and current_chars + size > 4000:
                blocks.append(current)
                current = []
                current_chars = 0
            current.append(item)
            current_chars += size
        if current:
            blocks.append(current)
        for index, block in enumerate(blocks):
            first = block[0]
            units.append(
                {
                    "unit_type": "chapter_block",
                    "work_id": work_id,
                    "work_title": first.get("work_title", ""),
                    "chapter": chapter if len(blocks) == 1 else f"{chapter}（块 {index + 1}/{len(blocks)}）",
                    "file_id": first.get("file_id", ""),
                    "page_start": min(int(s.get("page_start", 0) or 0) for s in block),
                    "page_end": max(int(s.get("page_end", 0) or 0) for s in block),
                    "segments": block,
                    "char_count": sum(_char_count(s) for s in block),
                    "fingerprint": _unit_fingerprint(block),
                    "limitation": "作品数量不足 3 部，采用非连续章节/页码块划分；同一作品的连续叙事可能带来更高泄漏与风格同质性风险。",
                }
            )
    units.sort(key=lambda u: (u["page_start"], u["chapter"]))
    return units, "chapter_fallback"


def _assign_work_units(units: list[dict[str, Any]], ratios: dict[str, float]) -> dict[str, list[dict[str, Any]]]:
    total_chars = sum(u["char_count"] for u in units) or 1
    targets = {split: total_chars * ratio for split, ratio in ratios.items()}
    remaining = list(units)
    assignment: dict[str, list[dict[str, Any]]] = {"train": [], "val": [], "test": []}

    def pick_closest(target_key: str) -> dict[str, Any] | None:
        nonlocal remaining
        if not remaining:
            return None
        feasible = [u for u in remaining if u["char_count"] <= max(targets[target_key] * 1.8, total_chars * 0.28)]
        pool = feasible or remaining
        chosen = min(pool, key=lambda u: (abs(u["char_count"] - targets[target_key]), -u["char_count"]))
        remaining.remove(chosen)
        assignment[target_key].append(chosen)
        return chosen

    if len(units) >= 3:
        pick_closest("test")
        pick_closest("val")

    # Distribute remaining largest units to the split with the largest unfilled quota.
    for unit in sorted(remaining, key=lambda u: -u["char_count"]):
        deficits = {
            split: targets[split] - sum(item["char_count"] for item in assignment[split])
            for split in ("test", "val", "train")
        }
        # Do not overstuff test/val once their quota is reasonably met.
        choices = [split for split in ("test", "val", "train") if deficits[split] > -targets[split] * 0.35]
        split = max(choices or list(deficits), key=lambda key: deficits[key])
        assignment[split].append(unit)
    return assignment


def _assign_chapter_units(units: list[dict[str, Any]], ratios: dict[str, float]) -> dict[str, list[dict[str, Any]]]:
    """Scatter test/val chapter blocks across the work to avoid a single contiguous holdout."""
    n = len(units)
    assignment = {unit_index: "train" for unit_index in range(n)}

    def spaced_positions(count: int, occupied: set[int]) -> list[int]:
        available = [i for i in range(n) if i not in occupied]
        if count <= 0 or not available:
            return []
        if count >= len(available):
            return available
        positions = []
        used = set(occupied)
        for k in range(count):
            target = round(k * (len(available) - 1) / max(1, count - 1)) if count > 1 else len(available) // 2
            candidates = sorted(
                available,
                key=lambda idx: (
                    min(abs(idx - other) for other in used) if used else -idx,
                    abs(idx - (k * max(1, n - 1) / max(1, count - 1))),
                ),
                reverse=True,
            )
            chosen = candidates[0]
            positions.append(chosen)
            used.add(chosen)
        return positions

    total_chars = sum(u["char_count"] for u in units) or 1
    test_count = max(1, round(n * ratios["test"])) if n >= 3 else (1 if n >= 2 else 0)
    val_count = max(1, round(n * ratios["val"])) if n >= 3 else (1 if n >= 2 else 0)
    test_positions = spaced_positions(min(test_count, max(0, n - 2)), set())
    for pos in test_positions:
        assignment[pos] = "test"
    val_positions = spaced_positions(min(val_count, max(0, n - len(test_positions) - 1)), set(test_positions))
    for pos in val_positions:
        assignment[pos] = "val"

    result: dict[str, list[dict[str, Any]]] = {"train": [], "val": [], "test": []}
    for index, unit in enumerate(units):
        result[assignment[index]].append(unit)
    return result


def assign_dataset(
    segments: list[dict[str, Any]],
    ratios: dict[str, float] | None = None,
) -> tuple[dict[str, str], list[dict[str, Any]], dict[str, Any]]:
    ratios = {**DEFAULT_RATIOS, **(ratios or {})}
    total_ratio = sum(ratios.values())
    if abs(total_ratio - 1.0) > 0.01:
        ratios = {key: value / total_ratio for key, value in ratios.items()}
    units, strategy = build_units(segments)
    if strategy == "work":
        grouped = _assign_work_units(units, ratios)
    else:
        grouped = _assign_chapter_units(units, ratios)

    assignments: dict[str, str] = {}
    dataset_units: list[dict[str, Any]] = []
    for split, split_units in grouped.items():
        for unit in split_units:
            unit_id = new_id("unit")
            segment_ids = []
            for segment in unit["segments"]:
                segment_id = segment.get("id") or segment.get("segment_id")
                assignments[segment_id] = split
                segment_ids.append(segment_id)
            dataset_units.append(
                {
                    "id": unit_id,
                    "split": split,
                    "unit_type": unit["unit_type"],
                    "work_id": unit["work_id"],
                    "work_title": unit["work_title"],
                    "chapter": unit["chapter"],
                    "file_id": unit["file_id"],
                    "page_start": unit["page_start"],
                    "page_end": unit["page_end"],
                    "segment_ids": segment_ids,
                    "char_count": unit["char_count"],
                    "fingerprint": unit["fingerprint"],
                    "assignment_reason": "整部作品优先" if unit["unit_type"] == "work" else "作品不足时的非连续章节/页码块降级方案",
                    "limitation": unit.get("limitation", ""),
                    "created_at": utc_now(),
                }
            )

    # Excluded segments remain outside all three datasets.
    for segment in segments:
        segment_id = segment.get("id") or segment.get("segment_id")
        assignments.setdefault(segment_id, "excluded" if int(segment.get("include", 0) or 0) == 0 else "train")
    summary = {
        "strategy": strategy,
        "ratios_requested": ratios,
        "unit_counts": {split: len(grouped[split]) for split in ("train", "val", "test")},
        "segment_counts": {
            split: sum(1 for value in assignments.values() if value == split)
            for split in ("train", "val", "test", "excluded")
        },
        "char_counts": {
            split: sum(u["char_count"] for u in grouped[split]) for split in ("train", "val", "test")
        },
        "limitations": sorted({u.get("limitation", "") for u in dataset_units if u.get("limitation")}),
    }
    return assignments, dataset_units, summary


def _shingles(text: str, k: int = 8) -> set[str]:
    normalized = re.sub(r"[\s\W_0-9a-zA-Z]+", "", text or "")
    if len(normalized) < k:
        return {normalized} if normalized else set()
    return {normalized[i : i + k] for i in range(len(normalized) - k + 1)}


def check_leakage(segments: list[dict[str, Any]], assignments: dict[str, str]) -> dict[str, Any]:
    eligible = [
        s
        for s in segments
        if assignments.get(s.get("id") or s.get("segment_id")) in {"train", "val", "test"}
        and (s.get("clean_text") or "").strip()
        and int(s.get("include", 0) or 0) == 1
        and len(re.sub(r"[\s\W_]+", "", s.get("clean_text") or "", flags=re.UNICODE)) >= 24
    ]
    by_id = {s.get("id") or s.get("segment_id"): s for s in eligible}
    exact_groups: dict[str, list[str]] = defaultdict(list)
    for segment in eligible:
        fp = segment.get("fingerprint") or fingerprint_text(segment.get("clean_text") or "")
        exact_groups[fp].append(segment.get("id") or segment.get("segment_id"))

    exact_violations = []
    for fp, ids in exact_groups.items():
        splits = {assignments.get(seg_id) for seg_id in ids}
        if len(splits) > 1:
            exact_violations.append(
                {
                    "fingerprint": fp,
                    "segment_ids": ids,
                    "splits": sorted(splits),
                    "severity": "blocking",
                    "message": "完全相同文本跨数据集出现。",
                }
            )

    shingle_sets: dict[str, set[str]] = {}
    postings: dict[str, list[str]] = defaultdict(list)
    for segment in eligible:
        seg_id = segment.get("id") or segment.get("segment_id")
        shingles = _shingles(segment.get("clean_text") or "")
        if len(shingles) < 8:
            continue
        shingle_sets[seg_id] = shingles
        for shingle in shingles:
            postings[shingle].append(seg_id)

    pair_common: dict[tuple[str, str], int] = defaultdict(int)
    for shingle, ids in postings.items():
        if len(ids) < 2 or len(ids) > 30:
            continue
        for i, left in enumerate(ids):
            for right in ids[i + 1 :]:
                if assignments.get(left) == assignments.get(right):
                    continue
                pair = (min(left, right), max(left, right))
                pair_common[pair] += 1

    near_violations = []
    for (left_id, right_id), common in pair_common.items():
        left_set = shingle_sets.get(left_id, set())
        right_set = shingle_sets.get(right_id, set())
        if not left_set or not right_set:
            continue
        union = len(left_set | right_set)
        jaccard = common / max(1, union)
        overlap = common / max(1, min(len(left_set), len(right_set)))
        if jaccard >= 0.30 or overlap >= 0.65:
            left = by_id.get(left_id, {})
            right = by_id.get(right_id, {})
            near_violations.append(
                {
                    "segment_ids": [left_id, right_id],
                    "splits": [assignments.get(left_id), assignments.get(right_id)],
                    "jaccard": round(jaccard, 3),
                    "overlap_coefficient": round(overlap, 3),
                    "severity": "blocking" if "test" in {assignments.get(left_id), assignments.get(right_id)} else "warning",
                    "left_locator": {key: left.get(key) for key in ("work_title", "chapter", "page_start", "page_end")},
                    "right_locator": {key: right.get(key) for key in ("work_title", "chapter", "page_start", "page_end")},
                    "message": "跨训练/验证/测试集检测到高度近重复段落。",
                }
            )
    near_violations.sort(key=lambda item: item["jaccard"], reverse=True)

    return {
        "checked_segments": len(eligible),
        "exact_violation_count": len(exact_violations),
        "near_violation_count": len(near_violations),
        "exact_violations": exact_violations[:100],
        "near_violations": near_violations[:100],
        "status": "fail" if exact_violations or any(v["severity"] == "blocking" for v in near_violations) else "pass",
        "note": "检查基于归一化字符指纹与 8-gram 重叠；无法保证发现所有改写级泄漏，人工抽查仍有必要。",
        "checked_at": utc_now(),
    }
