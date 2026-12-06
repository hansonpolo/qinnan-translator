from __future__ import annotations

import json
from typing import Any, Callable

from ..analysis.features import compute_statistics
from ..analysis.features import split_sentences
from ..analysis.metrics import content_retention, ngram_f1
from ..analysis.mining import extract_alignment_rules, page_label as source_page_label, structural_rules
from ..analysis.normalizer import NORMALIZER_VERSION, local_modernize, neutralize_for_writer
from ..analysis.splitting import assign_dataset, check_leakage
from ..analysis.splitting import _shingles
from ..db import transaction
from ..model_io import extract_translation, parse_json_loose
from ..parsers.service import process_file
from ..providers.client import chat_completion, get_config
from ..providers.errors import ModelNotConfiguredError, ProviderCallError
from ..util import fingerprint_text, new_id, page_in_ranges, parse_page_ranges, utc_now
from . import store
from .store import log, update_job, update_step
from .hypotheses import seed_hypotheses, verify_hypotheses
from .prompts import (
    RULE_EXTRACTION_SYSTEM,
    TRANSCRIPTION_SYSTEM,
    rule_extraction_user_prompt,
    transcription_user_prompt,
)


PIPELINE_KEYS = [key for key, _, _ in store.STEP_DEFS if key != "final_test"]


class JobCancelled(RuntimeError):
    pass


def _cancelled(job_id: str) -> bool:
    job = store.get_job(job_id)
    return bool(job and job.get("status") in {"cancelling", "cancelled"})


def _check_cancel(job_id: str) -> None:
    if _cancelled(job_id):
        raise JobCancelled("任务已被用户取消；已完成的分块和产物已保留，可恢复或重跑。")


def _job_config(job_id: str) -> tuple[dict[str, Any], dict[str, Any]]:
    job = store.get_job(job_id)
    if not job:
        raise FileNotFoundError(job_id)
    config = json.loads(job.get("config") or "{}")
    scope = json.loads(job.get("scope") or "{}")
    return job, {**config, "_scope": scope}


def _rows_to_segments(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    result = []
    for row in rows:
        item = dict(row)
        for key in ("scene_tags", "metadata"):
            value = item.get(key)
            if isinstance(value, str):
                try:
                    item[key] = json.loads(value or ("[]" if key == "scene_tags" else "{}"))
                except json.JSONDecodeError:
                    item[key] = [] if key == "scene_tags" else {}
        if isinstance(item.get("metadata"), dict):
            item.setdefault("period", item["metadata"].get("period", ""))
            item.setdefault("genre", item["metadata"].get("genre", ""))
        result.append(item)
    return result


def load_segments(job_id: str, split: str = "", active_only: bool = False) -> list[dict[str, Any]]:
    sql = "SELECT * FROM job_segments WHERE job_id=?"
    params: list[Any] = [job_id]
    if split:
        sql += " AND split=?"
        params.append(split)
    if active_only:
        sql += " AND include=1"
    sql += " ORDER BY file_id, work_id, page_start, para_index, id"
    with transaction() as conn:
        rows = [dict(row) for row in conn.execute(sql, params).fetchall()]
    return _rows_to_segments(rows)


def _segment_in_scope(segment: dict[str, Any], ranges: list[tuple[int, int]]) -> bool:
    start = int(segment.get("page_start") or 0)
    end = int(segment.get("page_end") or start)
    for page in range(start, end + 1):
        if page_in_ranges(page, ranges):
            return True
    return False


def step_snapshot_clean(job_id: str) -> dict[str, Any]:
    job, config = _job_config(job_id)
    scope = config.get("_scope") or {}
    with transaction() as conn:
        job_files = [dict(row) for row in conn.execute(
            "SELECT * FROM job_files WHERE job_id=? ORDER BY rowid", (job_id,)
        ).fetchall()]
    if not job_files:
        raise RuntimeError("训练任务没有选择任何语料文件。请返回语料上传区选择文件后新建任务。")

    file_reports = []
    file_errors = []
    all_copied = []
    with transaction() as conn:
        conn.execute("DELETE FROM job_segments WHERE job_id=?", (job_id,))

    for job_file in job_files:
        _check_cancel(job_id)
        file_id = job_file["file_id"]
        file_scope = json.loads(job_file.get("scope") or "{}")
        ranges = parse_page_ranges(file_scope.get("page_ranges"), 10**9)
        file_row = None
        with transaction() as conn:
            file_row = conn.execute("SELECT * FROM files WHERE id=?", (file_id,)).fetchone()
        if not file_row:
            file_errors.append({"file_id": file_id, "error": "文件记录不存在"})
            continue
        file_row = dict(file_row)
        if file_row.get("status") in {"uploaded", "failed", "needs_ocr", "ocr_partial_failed"}:
            try:
                file_row = process_file(file_id)
            except Exception as exc:
                file_errors.append({"file_id": file_id, "name": file_row.get("original_name"), "error": str(exc)[:1000]})
                log(job_id, f"文件解析失败：{file_row.get('original_name')}：{exc}", "error")

        with transaction() as conn:
            segment_rows = [dict(row) for row in conn.execute(
                "SELECT * FROM segments WHERE file_id=? ORDER BY page_start, para_index", (file_id,)
            ).fetchall()]
            page_rows = [dict(row) for row in conn.execute(
                "SELECT page_index, source_mode, ocr_status FROM pages WHERE file_id=?", (file_id,)
            ).fetchall()]
        insert_params: list[tuple] = []

        copied_for_file = 0
        for segment in segment_rows:
            if not _segment_in_scope(segment, ranges):
                continue
            include = int(segment.get("include") or 0)
            exclude_reason = segment.get("exclude_reason") or ""
            content_class = segment.get("content_class") or "unknown"
            if config.get("include_auxiliary") and content_class == "preface_letter":
                include = 1
                exclude_reason = "用户在本次任务中确认将作家序跋/书信作为辅助证据；保留来源标签。"
            meaningful = sum(1 for ch in (segment.get("text_clean") or "") if ch.isalnum() or "\u4e00" <= ch <= "\u9fff")
            if meaningful < 4:
                include = 0
                content_class = "empty_or_too_short"
                exclude_reason = "空段或有效字符过少，不进入核心样本与泄漏检查。"
            job_segment_id = new_id("jseg")
            metadata = json.loads(segment.get("metadata") or "{}")
            metadata.update({
                "original_file_id": file_id,
                "selected_scope": file_scope,
                "job_id": job_id,
            })
            work_meta = (config.get("work_metadata") or {}).get(segment.get("work_title") or "", {})
            if isinstance(work_meta, dict):
                if work_meta.get("period"):
                    metadata["period"] = work_meta["period"]
                if work_meta.get("genre"):
                    metadata["genre"] = work_meta["genre"]
                if work_meta.get("author_note"):
                    metadata["work_metadata_note"] = work_meta["author_note"]
            insert_params.append(
                (
                    job_segment_id, job_id, segment["id"], file_id, segment.get("work_id", ""),
                    segment.get("work_title", ""), segment.get("chapter", ""),
                    segment.get("page_start", 0), segment.get("page_end", 0), segment.get("para_index", 0),
                    segment.get("text_raw", ""), segment.get("text_clean", ""), content_class,
                    segment.get("scene_tags", "[]"), include, exclude_reason,
                    segment.get("fingerprint", ""), "", json.dumps(metadata, ensure_ascii=False), utc_now(),
                )
            )
            copied_for_file += 1
            all_copied.append({"id": job_segment_id, **segment})

        if insert_params:
            with transaction() as conn:
                conn.executemany(
                    """INSERT INTO job_segments(id,job_id,segment_id,file_id,work_id,work_title,chapter,
                       page_start,page_end,para_index,raw_text,clean_text,content_class,scene_tags,include,
                       exclude_reason,fingerprint,split,metadata,created_at)
                       VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    insert_params,
                )

        metadata = json.loads(file_row.get("metadata") or "{}")
        seg_report = metadata.get("segmentation_report") or {}
        ocr_total = len(page_rows)
        ocr_anomaly = sum(
            1 for page in page_rows
            if page.get("source_mode") in {"ocr", "manual"} or page.get("ocr_status") in {"failed", "unavailable", "pending"}
        )
        file_reports.append({
            "file_id": file_id,
            "original_name": file_row.get("original_name"),
            "sha256": file_row.get("sha256"),
            "detected_type": file_row.get("detected_type"),
            "page_count": file_row.get("page_count"),
            "status": file_row.get("status"),
            "scope": file_scope,
            "segments_in_scope": copied_for_file,
            "ocr_anomaly_pages": ocr_anomaly,
            "ocr_anomaly_ratio": round(ocr_anomaly / ocr_total, 4) if ocr_total else 0,
            "cleaning": seg_report,
            "duplicate_of": file_row.get("duplicate_of"),
            "error": next((item.get("error") for item in file_errors if item.get("file_id") == file_id), ""),
        })

    segments = load_segments(job_id)
    if not segments:
        raise RuntimeError(
            "所选页范围内没有可训练文本。扫描版 PDF 请先在文献/语料页完成本地 OCR 或人工校订，"
            "也可能是所选范围仅包含封面、目录或被排除的注释。"
        )

    included = [s for s in segments if int(s.get("include") or 0) == 1]
    excluded = [s for s in segments if int(s.get("include") or 0) == 0]
    work_titles = {s.get("work_title") for s in segments if s.get("work_title")}
    missing_metadata = sum(1 for s in segments if not s.get("work_title") or not s.get("chapter") or s.get("page_start") is None)
    fingerprint_counts: dict[str, int] = {}
    for segment in segments:
        fingerprint_counts[segment.get("fingerprint")] = fingerprint_counts.get(segment.get("fingerprint"), 0) + 1
    duplicate_fingerprints = sum(count - 1 for count in fingerprint_counts.values() if count > 1)
    corpus_report = {
        "job_id": job_id,
        "generated_at": utc_now(),
        "total_files": len(job_files),
        "file_errors": file_errors,
        "total_segments": len(segments),
        "included_segments": len(included),
        "excluded_segment_count": len(excluded),
        "total_chars": sum(len(s.get("raw_text") or "") for s in segments),
        "valid_chars": sum(len(s.get("clean_text") or "") for s in included),
        "work_count": len(work_titles),
        "work_titles": sorted(title for title in work_titles if title),
        "ocr_anomaly_ratio": round(
            sum(f.get("ocr_anomaly_pages", 0) for f in file_reports)
            / max(1, sum(f.get("page_count") or 0 for f in file_reports)),
            4,
        ),
        "metadata_missing_segments": missing_metadata,
        "duplicate_fingerprint_segments": duplicate_fingerprints,
        "contamination_risks": [
            risk for risk in [
                "存在重复文件或重复文本指纹，需检查是否为同一作品重复导入。" if duplicate_fingerprints else "",
                "存在解析/OCR 失败文件，请在文件清单中处理后重跑本步。" if file_errors else "",
                "作品数量少于 3 时将降级为非连续章节划分，并标记泄漏风险。" if len(work_titles) < 3 else "",
                "编辑注释、序跋或评论默认未进入核心样本；如人工纳入，已保留来源标签。" if excluded else "",
            ] if risk
        ],
        "files": file_reports,
        "excluded_items": [
            {
                "work_title": s.get("work_title"), "chapter": s.get("chapter"),
                "page_start": (int(s.get("page_start") or 0) + 1), "content_class": s.get("content_class"),
                "exclude_reason": s.get("exclude_reason"), "segment_id": s.get("segment_id"),
            }
            for s in excluded[:500]
        ],
    }
    store.save_json_artifact(job_id, "snapshot_clean", "segments.jsonl", [])  # ensure file? We'll write JSONL below.
    seg_path = store.step_dir(job_id, "snapshot_clean") / "segments.jsonl"
    with seg_path.open("w", encoding="utf-8") as handle:
        for segment in segments:
            handle.write(json.dumps(segment, ensure_ascii=False, default=str) + "\n")
    artifacts = store.step_artifacts(job_id, "snapshot_clean")
    artifacts["segments.jsonl"] = str(seg_path)
    update_step(job_id, "snapshot_clean", artifacts=artifacts)
    store.save_json_artifact(job_id, "snapshot_clean", "corpus-report.json", corpus_report)
    store.save_text_artifact(
        job_id,
        "snapshot_clean",
        "corpus-report.md",
        "# 语料报告\n\n```json\n" + json.dumps(corpus_report, ensure_ascii=False, indent=2)[:30000] + "\n```\n",
    )
    store.update_counts(
        job_id,
        total_segments=len(segments),
        included_segments=len(included),
        excluded_segments=len(excluded),
        valid_chars=corpus_report["valid_chars"],
        work_count=len(work_titles),
        file_errors=len(file_errors),
    )
    log(job_id, f"语料快照完成：{len(segments)} 段，核心纳入 {len(included)} 段，作品 {len(work_titles)} 个。")
    return corpus_report


def _quarantine_for_leakage(job_id: str, segments: list[dict[str, Any]], leakage: dict[str, Any]) -> list[str]:
    by_id = {s["id"]: s for s in segments}
    to_quarantine: set[str] = set()

    def choose(ids: list[str]) -> None:
        split_of = {sid: (by_id.get(sid) or {}).get("split", "") for sid in ids}
        test_ids = [sid for sid, split in split_of.items() if split == "test"]
        if test_ids:
            for sid in ids:
                if sid not in test_ids:
                    to_quarantine.add(sid)
            return
        train_ids = [sid for sid, split in split_of.items() if split == "train"]
        if train_ids:
            to_quarantine.add(train_ids[0])
        elif len(ids) > 1:
            to_quarantine.add(ids[0])

    for violation in leakage.get("exact_violations", []):
        choose(violation.get("segment_ids", []))
    for violation in leakage.get("near_violations", []):
        choose(violation.get("segment_ids", []))

    quarantined = []
    with transaction() as conn:
        for segment_id in to_quarantine:
            row = conn.execute("SELECT metadata FROM job_segments WHERE id=? AND job_id=?", (segment_id, job_id)).fetchone()
            if not row:
                continue
            metadata = json.loads(row["metadata"] or "{}")
            metadata["leakage_quarantined"] = True
            metadata["quarantine_reason"] = "与验证/最终测试或其他数据集存在完全/近重复；为保护隔离而移出训练材料。"
            conn.execute(
                "UPDATE job_segments SET include=0, split='excluded', exclude_reason=?, metadata=? WHERE id=? AND job_id=?",
                ("泄漏检查隔离：与其他数据集近重复", json.dumps(metadata, ensure_ascii=False), segment_id, job_id),
            )
            if segment_id in by_id:
                by_id[segment_id]["include"] = 0
                by_id[segment_id]["split"] = "excluded"
            quarantined.append(segment_id)
    return quarantined


def step_split_leakage(job_id: str) -> dict[str, Any]:
    job, config = _job_config(job_id)
    segments = load_segments(job_id)
    assignments, units, summary = assign_dataset(segments, config.get("split_ratios"))
    with transaction() as conn:
        conn.execute("DELETE FROM dataset_units WHERE job_id=?", (job_id,))
        conn.execute("DELETE FROM leakage_checks WHERE job_id=?", (job_id,))
        for segment_id, split in assignments.items():
            conn.execute(
                "UPDATE job_segments SET split=? WHERE id=? AND job_id=?",
                (split, segment_id, job_id),
            )
        for unit in units:
            conn.execute(
                """INSERT INTO dataset_units(id,job_id,split,unit_type,work_id,work_title,chapter,file_id,
                   page_start,page_end,segment_ids,char_count,fingerprint,assignment_reason,limitation,created_at)
                   VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (
                    unit["id"], job_id, unit["split"], unit["unit_type"], unit["work_id"], unit["work_title"],
                    unit["chapter"], unit["file_id"], unit["page_start"], unit["page_end"],
                    json.dumps(unit["segment_ids"], ensure_ascii=False), unit["char_count"], unit["fingerprint"],
                    unit["assignment_reason"], unit["limitation"], utc_now(),
                ),
            )

    # Refresh in-memory split labels before leakage check.
    for segment in segments:
        segment["split"] = assignments.get(segment["id"], segment.get("split", ""))
    leakage = check_leakage(segments, assignments)
    quarantined = []
    if leakage.get("exact_violations") or leakage.get("near_violations"):
        quarantined = _quarantine_for_leakage(job_id, segments, leakage)
        active_segments = [s for s in segments if int(s.get("include") or 0) == 1]
        active_assignments = {s["id"]: s.get("split") for s in active_segments}
        leakage_after = check_leakage(active_segments, active_assignments)
        leakage["mitigation"] = {
            "quarantined_segment_ids": quarantined,
            "recheck_status": leakage_after.get("status"),
            "remaining_exact": leakage_after.get("exact_violation_count"),
            "remaining_near": leakage_after.get("near_violation_count"),
            "note": "已将跨集重复中的训练/验证副本隔离；最终测试副本保留。若验证集与测试集重叠，应另备独立测试集。",
        }
        leakage["status"] = "mitigated" if leakage_after.get("status") == "pass" else "fail"

    with transaction() as conn:
        for violation in leakage.get("exact_violations", [])[:100]:
            conn.execute(
                "INSERT INTO leakage_checks(id,job_id,check_type,severity,payload,created_at) VALUES(?,?,?,?,?,?)",
                (new_id("leak"), job_id, "exact_fingerprint", violation.get("severity", "blocking"), json.dumps(violation, ensure_ascii=False), utc_now()),
            )
        for violation in leakage.get("near_violations", [])[:100]:
            conn.execute(
                "INSERT INTO leakage_checks(id,job_id,check_type,severity,payload,created_at) VALUES(?,?,?,?,?,?)",
                (new_id("leak"), job_id, "near_duplicate", violation.get("severity", "warning"), json.dumps(violation, ensure_ascii=False), utc_now()),
            )

    split_payload = {"summary": summary, "units": units, "assignments": assignments, "quarantined": quarantined}
    store.save_json_artifact(job_id, "split_leakage", "dataset-split.json", split_payload)
    store.save_json_artifact(job_id, "split_leakage", "leakage-report.json", leakage)
    store.save_text_artifact(
        job_id,
        "split_leakage",
        "dataset-report.md",
        "# 数据隔离与泄漏检查\n\n```json\n" + json.dumps({"summary": summary, "leakage": {k: v for k, v in leakage.items() if "violations" not in k}}, ensure_ascii=False, indent=2)[:30000] + "\n```\n",
    )
    counts = summary.get("segment_counts", {})
    store.update_counts(
        job_id,
        train_segments=counts.get("train", 0),
        val_segments=counts.get("val", 0),
        test_segments=counts.get("test", 0),
        split_strategy=summary.get("strategy"),
        leakage_status=leakage.get("status"),
        quarantined_segments=len(quarantined),
    )
    if leakage.get("status") == "fail":
        raise RuntimeError("数据隔离后仍存在跨集近重复/泄漏风险；请更换或重新划分作品/章节后再生成规则与索引。详见 leakage-report.json。")
    log(job_id, f"数据隔离完成：{summary}；泄漏检查 {leakage.get('status')}，隔离 {len(quarantined)} 段。")
    return {"summary": summary, "leakage": leakage, "units": units}


def step_statistics(job_id: str) -> dict[str, Any]:
    job, config = _job_config(job_id)
    train_segments = load_segments(job_id, split="train", active_only=True)
    if len(train_segments) < 3:
        raise RuntimeError("训练集有效段落过少（少于 3 段），无法计算稳定统计；请增加语料或调整划分范围。")
    reference_segments = []
    reference_ids = config.get("reference_file_ids") or []
    if reference_ids:
        placeholders = ",".join("?" for _ in reference_ids)
        with transaction() as conn:
            rows = conn.execute(
                f"SELECT * FROM segments WHERE include=1 AND file_id IN ({placeholders})", tuple(reference_ids)
            ).fetchall()
        reference_segments = _rows_to_segments([dict(row) for row in rows])
    stats = compute_statistics(train_segments, reference_segments=reference_segments)
    stats["scope_note"] = "所有用于规则生成的统计仅来自训练集；验证集和最终测试集不参与。"
    stats["dataset_counts"] = json.loads(job.get("counts") or "{}")
    store.save_json_artifact(job_id, "statistics", "style-statistics.json", stats)
    markdown = [
        "# 文体统计（仅训练集）",
        f"- 段落：{stats.get('segment_count')}；中文字数：{stats.get('cjk_char_count')}；句数：{stats.get('sentence_count')}",
        f"- 置信度：{(stats.get('confidence') or {}).get('label')}",
        f"- 句长：{json.dumps(stats.get('sentence_length'), ensure_ascii=False)}",
        f"- 场景分布：{json.dumps(stats.get('scene_distribution'), ensure_ascii=False)}",
        "",
        "## 提示",
        *[f"- {item}" for item in (stats.get("confidence") or {}).get("warnings", [])],
        "",
        "## 区别性",
        (stats.get("distinctiveness_vs_reference") or {}).get("note", ""),
    ]
    store.save_text_artifact(job_id, "statistics", "style-statistics.md", "\n".join(markdown))
    store.update_counts(
        job_id,
        train_chars=stats.get("cjk_char_count", 0),
        sentence_count=stats.get("sentence_count", 0),
        scene_count=len(stats.get("scene_distribution") or {}),
        confidence=(stats.get("confidence") or {}).get("level", "low"),
    )
    log(job_id, f"文体统计完成：{stats.get('cjk_char_count')} 个中文字，{stats.get('segment_count')} 段。")
    return stats


def _chunk_segment(segment: dict[str, Any], max_chars: int) -> list[dict[str, Any]]:
    text = (segment.get("clean_text") or "").strip()
    if not text:
        return []
    if len(text) <= max_chars:
        return [{**segment, "chunk_index": 0, "chunk_text": text}]
    chunks = []
    buffer = ""
    chunk_index = 0
    for sentence in split_sentences(text):
        if len(sentence) > max_chars:
            if buffer:
                chunks.append({**segment, "chunk_index": chunk_index, "chunk_text": buffer.strip()})
                chunk_index += 1
                buffer = ""
            for start in range(0, len(sentence), max_chars):
                chunks.append({**segment, "chunk_index": chunk_index, "chunk_text": sentence[start : start + max_chars]})
                chunk_index += 1
            continue
        if len(buffer) + len(sentence) > max_chars and buffer:
            chunks.append({**segment, "chunk_index": chunk_index, "chunk_text": buffer.strip()})
            chunk_index += 1
            buffer = sentence
        else:
            buffer += sentence
    if buffer.strip():
        chunks.append({**segment, "chunk_index": chunk_index, "chunk_text": buffer.strip()})
    return chunks


def _group_training_chunks(segments: list[dict[str, Any]], max_chars: int) -> list[dict[str, Any]]:
    chunks: list[dict[str, Any]] = []
    buffer_pieces: list[dict[str, Any]] = []
    buffer_len = 0

    def flush() -> None:
        nonlocal buffer_pieces, buffer_len
        if not buffer_pieces:
            return
        first = buffer_pieces[0]
        last = buffer_pieces[-1]
        segment_ids = []
        scenes = set()
        for piece in buffer_pieces:
            seg_id = piece.get("segment_id") or piece.get("id")
            if seg_id and seg_id not in segment_ids:
                segment_ids.append(seg_id)
            scenes.update(piece.get("scene_tags") or [])
        chunk = {
            **first,
            "chunk_text": "\n".join(piece.get("chunk_text", "") for piece in buffer_pieces).strip(),
            "page_start": min(int(p.get("page_start") or 0) for p in buffer_pieces),
            "page_end": max(int(p.get("page_end") or p.get("page_start") or 0) for p in buffer_pieces),
            "segment_id": first.get("segment_id") or first.get("id"),
            "segment_ids": segment_ids,
            "scene_tags": sorted(scenes),
            "chunk_index": len(chunks),
        }
        chunks.append(chunk)
        buffer_pieces = []
        buffer_len = 0

    for segment in segments:
        for piece in _chunk_segment(segment, max_chars):
            same_context = (
                not buffer_pieces
                or (
                    piece.get("work_id") == buffer_pieces[-1].get("work_id")
                    and piece.get("chapter") == buffer_pieces[-1].get("chapter")
                )
            )
            piece_len = len(piece.get("chunk_text") or "")
            if not same_context or (buffer_pieces and buffer_len + piece_len > max_chars):
                flush()
            buffer_pieces.append(piece)
            buffer_len += piece_len
            if buffer_len >= max_chars:
                flush()
    flush()
    return chunks


def select_diverse(items: list[dict[str, Any]], max_items: int) -> list[dict[str, Any]]:
    """Deterministic evenly-spaced selection over work-grouped, ordered items."""
    if not max_items or max_items <= 0 or len(items) <= max_items:
        return items
    if max_items == 1:
        return [items[len(items) // 2]]
    indexes = sorted({int(round(i * (len(items) - 1) / (max_items - 1))) for i in range(max_items)})
    selected = [items[i] for i in indexes]
    # Preserve original order and avoid duplicates caused by rounding.
    unique = []
    seen = set()
    for item in selected:
        key = id(item)
        if key not in seen:
            seen.add(key)
            unique.append(item)
    return unique


def _test_leakage_index(job_id: str) -> tuple[set[str], dict[str, set[str]], dict[str, dict[str, Any]]]:
    test_segments = load_segments(job_id, split="test", active_only=True)
    fingerprints = {s.get("fingerprint") for s in test_segments if s.get("fingerprint")}
    postings: dict[str, set[str]] = {}
    by_id = {}
    for segment in test_segments:
        seg_id = segment.get("segment_id") or segment.get("id")
        by_id[seg_id] = segment
        for shingle in _shingles(segment.get("clean_text") or ""):
            postings.setdefault(shingle, set()).add(seg_id)
    return fingerprints, postings, by_id


def _leakage_overlap(text: str, fingerprints: set[str], postings: dict[str, set[str]]) -> tuple[float, str]:
    from ..util import fingerprint_text

    if fingerprint_text(text) in fingerprints:
        return 1.0, "exact_fingerprint"
    shingles = _shingles(text)
    if not shingles:
        return 0.0, ""
    counts: dict[str, int] = {}
    for shingle in shingles:
        for seg_id in postings.get(shingle, ()):
            counts[seg_id] = counts.get(seg_id, 0) + 1
    if not counts:
        return 0.0, ""
    seg_id, common = max(counts.items(), key=lambda item: item[1])
    # We do not store test shingle lengths here; common/len(query shingles) is conservative overlap.
    overlap = common / max(1, min(len(shingles), 2000))
    return overlap, seg_id


def _qc_pair(
    chunk: dict[str, Any],
    modern: str,
    target: str,
    leakage_data: tuple[set[str], dict[str, set[str]], dict[str, dict[str, Any]]],
) -> tuple[str, list[str], dict[str, Any]]:
    issues: list[str] = []
    metadata: dict[str, Any] = {}
    target_len = max(1, len(target))
    ratio = len(modern) / target_len
    if ratio < 0.35:
        issues.append("转写文本显著过短，可能过度删改。")
    elif ratio > 3.2:
        issues.append("转写文本显著过长，可能加入过多解释或改写。")
    retention = content_retention(target, modern)
    metadata["retention"] = retention
    if retention.get("number_recall", 1) < 0.7:
        issues.append("数字/时间表达保留不足，需检查人物事件与数量变化。")
    ngram = ngram_f1(modern, target, 2)
    metadata["char_bigram_f1"] = ngram
    if ngram.get("f1", 1) < 0.08:
        issues.append("现代中文与目标文本的字面重叠很低，可能发生内容漂移（也可能是大幅改写，需人工抽检）。")
    if chunk.get("content_class") in {"editorial_note", "criticism"}:
        issues.append("编辑注释或后世评论误入正文样本。")
        return "rejected", issues, metadata
    fingerprints, postings, _ = leakage_data
    overlap, matched = _leakage_overlap(modern + "\n" + target, fingerprints, postings)
    metadata["test_overlap"] = {"score": round(overlap, 3), "matched_segment": matched}
    if overlap >= 0.55:
        issues.append("样本与最终测试集高度近重复，已拒绝进入训练材料。")
        return "rejected", issues, metadata
    source_meta = chunk.get("metadata") if isinstance(chunk.get("metadata"), dict) else {}
    if source_meta.get("source_mode") == "ocr":
        issues.append("来源为 OCR 文本，建议人工抽检错字与断行。")
    classical_density = sum((modern or "").count(word) for word in ["之", "乎", "者", "也", "矣", "焉", "哉"]) * 1000 / max(1, len(modern))
    metadata["modern_classical_particle_density"] = round(classical_density, 2)
    if classical_density > 35:
        issues.append("合成普通中文仍含较多文言标记，存在风格标签泄漏风险。")
    status = "flagged" if issues else "passed"
    return status, issues, metadata


def step_pseudo_pairs(job_id: str) -> dict[str, Any]:
    job, config = _job_config(job_id)
    train_segments = load_segments(job_id, split="train", active_only=True)
    max_chars = int(config.get("pair_chunk_chars") or 900)
    chunks = _group_training_chunks(train_segments, max_chars)
    max_pairs = int(config.get("max_pairs") or 0)
    if max_pairs:
        before = len(chunks)
        chunks = select_diverse(chunks, min(max_pairs, len(chunks)))
        log(job_id, f"按预算从 {before} 个候选块中均匀选取 {len(chunks)} 个构造伪平行样本。")
    if not chunks:
        raise RuntimeError("训练集没有可用于构造样本对的有效段落。")

    leakage_data = _test_leakage_index(job_id)
    with transaction() as conn:
        conn.execute("DELETE FROM pairs WHERE job_id=?", (job_id,))

    pair_records = []
    total = len(chunks)
    for index, chunk in enumerate(chunks, start=1):
        _check_cancel(job_id)
        target = chunk.get("chunk_text") or chunk.get("clean_text") or ""
        locator = {
            "work": chunk.get("work_title"),
            "chapter": chunk.get("chapter"),
            "page": (int(chunk.get("page_start") or 0) + 1),
            "segment_id": chunk.get("segment_id"),
        }
        modern = ""
        model_name = "lu-xun-neutralizer-v1" if job.get("writer_key") == "lu_xun" else NORMALIZER_VERSION
        config_id = ""
        is_generative = 0
        method = "local_rule_normalizer_v1"
        warning = ""
        try:
            response = chat_completion(
                "modern_transcription",
                [
                    {"role": "system", "content": TRANSCRIPTION_SYSTEM},
                    {"role": "user", "content": transcription_user_prompt(target, locator=locator)},
                ],
                job_type="training",
                job_id=job_id,
                ref_id=chunk.get("segment_id") or chunk.get("id"),
                stage="pseudo_pair_transcription",
                config_id=config.get("modern_transcription_config_id", ""),
            )
            modern = extract_translation(response["text"], ["现代中文", "modern_chinese", "translation"])
            model_name = response.get("model") or ""
            config_id = response.get("config_id") or ""
            is_generative = 1
            method = "chat_completion"
        except ModelNotConfiguredError as exc:
            if not config.get("allow_local_normalizer"):
                update_step(job_id, "pseudo_pairs", status="waiting", error=str(exc))
                update_job(job_id, status="waiting_config", stage="pseudo_pairs", error=str(exc))
                raise ModelNotConfiguredError(
                    str(exc)
                    + " 如仅做离线流程试验，可在新建任务时显式启用“本地规则转写器（非生成模型、低质量）”；正式风格包应配置转写模型后重跑本步。"
                ) from exc
            modern = neutralize_for_writer(target, job.get("writer_key", ""))
            warning = "未配置转写模型；使用本地规则转写器。该文本不是生成模型结果，质量较低，必须人工抽检。"
            log(job_id, warning, "warning")
        except ProviderCallError as exc:
            update_step(job_id, "pseudo_pairs", status="failed", error=str(exc))
            raise

        if not modern.strip():
            modern = local_modernize(target) if config.get("allow_local_normalizer") else ""
            if not modern:
                raise RuntimeError(f"第 {index} 个样本块未返回有效转写文本，可恢复任务重试。")
        qc_status, issues, qc_metadata = _qc_pair(chunk, modern, target, leakage_data)
        if warning:
            issues.insert(0, warning)
        pair_id = new_id("pair")
        pair_metadata = {
            "input_nature": "synthetic_modern_chinese_not_historical_original",
            "target_nature": "real_writer_text",
            "chunk_index": chunk.get("chunk_index", 0),
            "locator": locator,
            "transcription_warning": warning,
            "qc": qc_metadata,
        }
        scene_tags = chunk.get("scene_tags") if isinstance(chunk.get("scene_tags"), list) else []
        record = {
            "id": pair_id,
            "job_id": job_id,
            "split": "train",
            "modern_text": modern,
            "target_text": target,
            "target_segment_id": chunk.get("segment_id") or chunk.get("id", ""),
            "source_file_id": chunk.get("file_id", ""),
            "work_title": chunk.get("work_title", ""),
            "chapter": chunk.get("chapter", ""),
            "page_start": chunk.get("page_start", 0),
            "page_end": chunk.get("page_end", 0),
            "scene_tags": scene_tags,
            "transcription_config_id": config_id,
            "model_name": model_name,
            "is_generative": is_generative,
            "method": method,
            "qc_status": qc_status,
            "qc_issues": issues,
            "fingerprint_modern": fingerprint_text(modern),
            "fingerprint_target": chunk.get("fingerprint", ""),
            "metadata": pair_metadata,
            "created_at": utc_now(),
        }
        with transaction() as conn:
            conn.execute(
                """INSERT INTO pairs(id,job_id,split,modern_text,target_text,target_segment_id,source_file_id,
                   work_title,chapter,page_start,page_end,scene_tags,transcription_config_id,model_name,
                   is_generative,method,qc_status,qc_issues,fingerprint_modern,fingerprint_target,metadata,created_at)
                   VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (
                    pair_id, job_id, "train", modern, target, record["target_segment_id"], record["source_file_id"],
                    record["work_title"], record["chapter"], record["page_start"], record["page_end"],
                    json.dumps(scene_tags, ensure_ascii=False), config_id, model_name, is_generative, method,
                    qc_status, json.dumps(issues, ensure_ascii=False), record["fingerprint_modern"],
                    record["fingerprint_target"], json.dumps(pair_metadata, ensure_ascii=False), utc_now(),
                ),
            )
        pair_records.append(record)
        update_step(job_id, "pseudo_pairs", progress=round(index / total, 3), stats={"generated": index, "total": total})
        if index % 5 == 0 or index == total:
            log(job_id, f"伪平行样本 {index}/{total}")

    qc_counts = {"passed": 0, "flagged": 0, "rejected": 0}
    for record in pair_records:
        qc_counts[record["qc_status"]] = qc_counts.get(record["qc_status"], 0) + 1
    pairs_path = store.step_dir(job_id, "pseudo_pairs") / "pairs.jsonl"
    with pairs_path.open("w", encoding="utf-8") as handle:
        for record in pair_records:
            handle.write(json.dumps(record, ensure_ascii=False, default=str) + "\n")
    artifacts = store.step_artifacts(job_id, "pseudo_pairs")
    artifacts["pairs.jsonl"] = str(pairs_path)
    update_step(job_id, "pseudo_pairs", artifacts=artifacts)
    qc_report = {
        "total": len(pair_records),
        "counts": qc_counts,
        "model_generated": sum(1 for r in pair_records if r["is_generative"]),
        "local_rule_generated": sum(1 for r in pair_records if not r["is_generative"]),
        "note": "输入为合成普通中文，不是历史原文；目标为真实作家文本。被拒绝样本不进入规则和索引。",
        "issues": [
            {"pair_id": r["id"], "qc_status": r["qc_status"], "issues": r["qc_issues"], "locator": r["metadata"]["locator"]}
            for r in pair_records if r["qc_status"] != "passed"
        ][:300],
    }
    store.save_json_artifact(job_id, "pseudo_pairs", "pair-qc-report.json", qc_report)
    store.update_counts(job_id, pair_count=len(pair_records), **{f"pairs_{k}": v for k, v in qc_counts.items()})
    usable = qc_counts["passed"] + qc_counts["flagged"]
    if usable == 0:
        raise RuntimeError("所有伪平行样本均未通过质量检查；请检查 OCR、转写模型或语料隔离后重跑。")
    log(job_id, f"伪平行样本完成：{len(pair_records)} 对，可用 {usable}，拒绝 {qc_counts['rejected']}。")
    return qc_report


def load_pairs(job_id: str, *, usable_only: bool = True) -> list[dict[str, Any]]:
    sql = "SELECT * FROM pairs WHERE job_id=? AND split='train'"
    if usable_only:
        sql += " AND qc_status!='rejected'"
    sql += " ORDER BY created_at, id"
    with transaction() as conn:
        rows = [dict(row) for row in conn.execute(sql, (job_id,)).fetchall()]
    for row in rows:
        for key in ("scene_tags", "qc_issues", "metadata"):
            try:
                row[key] = json.loads(row.get(key) or ("[]" if key != "metadata" else "{}"))
            except json.JSONDecodeError:
                row[key] = [] if key != "metadata" else {}
    return rows


RULE_DB_COLUMNS = [
    "writer_key",
    "rule_code", "name", "trigger_scene", "input_features", "action", "positive_example",
    "modern_example", "source_work", "source_chapter", "source_page", "source_segment_id",
    "support_count", "distinct_works", "period_scope", "genre_scope", "exclusions",
    "counter_examples", "evidence_level", "confidence", "status", "extraction_method",
    "evidence", "created_at", "updated_at",
]


def _insert_rule(conn, job_id: str, rule: dict[str, Any], pack_id: str = "") -> str:
    rule_id = rule.get("id") or new_id("rule")
    values = [rule_id, job_id, pack_id]
    placeholders = ["?", "?", "?"]
    now = utc_now()
    for column in RULE_DB_COLUMNS:
        if column == "created_at":
            value = rule.get("created_at") or now
        elif column == "updated_at":
            value = now
        elif column in {"evidence", "counter_examples"}:
            raw = rule.get(column)
            value = raw if isinstance(raw, str) else json.dumps(raw if raw is not None else {}, ensure_ascii=False)
        else:
            value = rule.get(column, "")
            if value is None:
                value = ""
        values.append(value)
        placeholders.append("?")
    conn.execute(
        f"INSERT INTO rules(id,job_id,pack_id,{', '.join(RULE_DB_COLUMNS)}) VALUES({', '.join(placeholders)})",
        values,
    )
    return rule_id


def _normalize_llm_rule(raw: dict[str, Any], index: int) -> dict[str, Any]:
    def first(*keys: str, default: Any = "") -> Any:
        for key in keys:
            if key in raw and raw[key] not in (None, ""):
                return raw[key]
        return default

    evidence = raw.get("evidence") if isinstance(raw.get("evidence"), dict) else {"raw": raw}
    try:
        confidence = float(first("confidence", default=0.3))
    except (TypeError, ValueError):
        confidence = 0.3
    try:
        support = int(first("support_count", "support", default=1))
    except (TypeError, ValueError):
        support = 1
    return {
        "rule_code": str(first("rule_code", "code", default=f"LLM-{index:03d}")),
        "name": str(first("name", "rule_name", default=f"候选规则 {index}")),
        "trigger_scene": str(first("trigger_scene", "scene", default="综合")),
        "input_features": str(first("input_features", "trigger", "features", default="")),
        "action": str(first("action", "transformation", "rule", default="")),
        "positive_example": str(first("positive_example", "target_example", "example", default="")),
        "modern_example": str(first("modern_example", "source_example", "modern_chinese_example", default="")),
        "source_work": str(first("source_work", "work", default="")),
        "source_chapter": str(first("source_chapter", "chapter", default="")),
        "source_page": str(first("source_page", "page", "page_number", default="")),
        "source_segment_id": str(first("source_segment_id", "segment_id", "evidence_id", default="")),
        "support_count": support,
        "distinct_works": int(first("distinct_works", "work_count", default=1) or 1),
        "period_scope": str(first("period_scope", "period", default="语料未标注时期")),
        "genre_scope": str(first("genre_scope", "genre", default="语料未标注文类")),
        "exclusions": str(first("exclusions", "exclusion", "do_not", default="不得改变人物、事件、数字和因果；不适用语境不得机械套用。")),
        "counter_examples": first("counter_examples", "counter_example", default=[]),
        "evidence_level": "unverified",
        "confidence": min(0.5, max(0.0, confidence)),
        "status": "candidate",
        "extraction_method": "llm_style_analysis",
        "evidence": {**evidence, "llm_source": True, "verification_status": "pending"},
    }


def step_rule_extraction(job_id: str) -> dict[str, Any]:
    job, config = _job_config(job_id)
    stats = load_job_json_artifact_safe(job_id, "statistics", "style-statistics.json", {})
    pairs = load_pairs(job_id, usable_only=True)
    if not pairs:
        raise RuntimeError("没有可用于规则提取的样本对。")

    code_prefix = "LIN" if job.get("writer_key") == "lin_shu" else "R"
    local_rules = extract_alignment_rules(pairs, code_prefix=code_prefix)
    local_rules.extend(structural_rules(pairs, stats, code_prefix=code_prefix))
    hypotheses = []
    if job.get("writer_key") == "lin_shu" or job.get("writer_name") == "林纾":
        hypotheses = verify_hypotheses(seed_hypotheses("lin_shu", "林纾"), pairs, stats)

    llm_rules: list[dict[str, Any]] = []
    analysis_config = get_config(config_id=config.get("style_analysis_config_id", ""), role="style_analysis")
    if analysis_config:
        batch_size = int(config.get("rule_batch_size") or 20)
        batches = [pairs[i : i + batch_size] for i in range(0, len(pairs), batch_size)]
        for batch_index, batch in enumerate(batches, start=1):
            _check_cancel(job_id)
            response = chat_completion(
                "style_analysis",
                [
                    {"role": "system", "content": RULE_EXTRACTION_SYSTEM},
                    {"role": "user", "content": rule_extraction_user_prompt(
                        writer_name=job.get("writer_name", ""),
                        goal_type=job.get("goal_type", ""),
                        stats_summary={k: v for k, v in stats.items() if k not in {"scene_profiles", "work_profiles"}},
                        pairs=batch,
                        hypotheses=hypotheses,
                        local_rules=local_rules[:30],
                    )},
                ],
                job_type="training",
                job_id=job_id,
                ref_id=f"rule_batch_{batch_index}",
                stage="rule_extraction",
                config_id=config.get("style_analysis_config_id", ""),
                temperature=0.2,
            )
            try:
                parsed = parse_json_loose(response["text"])
            except Exception as exc:
                raise RuntimeError(f"风格分析模型未返回可解析的规则 JSON：{exc}") from exc
            raw_rules = parsed.get("rules", parsed) if isinstance(parsed, dict) else parsed
            if not isinstance(raw_rules, list):
                raise RuntimeError("风格分析模型返回的 JSON 中缺少 rules 数组。")
            for index, raw in enumerate(raw_rules, start=len(llm_rules) + 1):
                if isinstance(raw, dict):
                    rule = _normalize_llm_rule(raw, index)
                    rule["evidence"].update({"model_call_id": response.get("call_id"), "batch_index": batch_index})
                    llm_rules.append(rule)
            update_step(job_id, "rule_extraction", progress=round(batch_index / len(batches), 3))
    elif not config.get("allow_local_only_training"):
        # Save local evidence before pausing so the user can inspect it.
        all_local = local_rules + hypotheses
        store.save_json_artifact(job_id, "rule_extraction", "local-candidate-rules.json", all_local)
        error = ModelNotConfiguredError(
            "尚未配置「风格分析模型」。系统已完成本地对齐挖掘并保存候选证据，但不会伪造 LLM 规则分析。"
            "请配置模型后恢复本步；如仅做离线流程试验，可显式启用本地证据归纳（规则需人工复核且风格包为低置信度草稿）。"
        )
        update_step(job_id, "rule_extraction", status="waiting", error=str(error))
        update_job(job_id, status="waiting_config", stage="rule_extraction", error=str(error))
        raise error
    else:
        log(job_id, "未配置风格分析模型；按任务设置使用本地证据归纳生成低置信度候选规则。", "warning")

    all_rules = local_rules + llm_rules + hypotheses
    # Ensure unique codes.
    seen_codes: dict[str, int] = {}
    for rule in all_rules:
        code = rule.get("rule_code") or "RULE"
        seen_codes[code] = seen_codes.get(code, 0) + 1
        if seen_codes[code] > 1:
            rule["rule_code"] = f"{code}-{seen_codes[code]}"

    with transaction() as conn:
        conn.execute("DELETE FROM rules WHERE job_id=? AND COALESCE(pack_id,'')=''", (job_id,))
        for rule in all_rules:
            rule.setdefault("writer_key", job.get("writer_key", ""))
            _insert_rule(conn, job_id, rule)
    store.save_json_artifact(job_id, "rule_extraction", "candidate-rules.json", all_rules)
    store.update_counts(
        job_id,
        candidate_rules=len(all_rules),
        llm_rules=len(llm_rules),
        local_rules=len(local_rules),
        hypotheses=len(hypotheses),
    )
    log(job_id, f"候选规则提取完成：本地 {len(local_rules)}，模型 {len(llm_rules)}，假设 {len(hypotheses)}。")
    return {"local": len(local_rules), "llm": len(llm_rules), "hypotheses": len(hypotheses)}


def load_job_json_artifact_safe(job_id: str, step: str, filename: str, default: Any) -> Any:
    try:
        return store.load_job_json_artifact(job_id, step, filename, default)
    except Exception:
        return default


def _normalize_for_match(text: str) -> str:
    import re

    return re.sub(r"[\s\W_]+", "", text or "", flags=re.UNICODE)


def _evidence_probe(example: str) -> str:
    normalized = _normalize_for_match(example)
    if len(normalized) <= 18:
        return normalized
    start = max(0, (len(normalized) - 18) // 2)
    return normalized[start : start + 18]


def step_rule_verification(job_id: str) -> dict[str, Any]:
    with transaction() as conn:
        rule_rows = [dict(row) for row in conn.execute(
            "SELECT * FROM rules WHERE job_id=? AND COALESCE(pack_id,'')='' ORDER BY rule_code", (job_id,)
        ).fetchall()]
        segment_rows = [dict(row) for row in conn.execute(
            "SELECT * FROM job_segments WHERE job_id=? AND split='train' AND include=1", (job_id,)
        ).fetchall()]
    if not rule_rows:
        raise RuntimeError("没有可回查的候选规则。")
    rule_config = job_config_safe(job_id)
    min_confidence = float(rule_config.get("rule_min_confidence", 0.55))
    for row in rule_rows:
        row["evidence"] = json.loads(row.get("evidence") or "{}")
        row["counter_examples"] = json.loads(row.get("counter_examples") or "[]")

    normalized_segments = []
    by_original_id: dict[str, dict[str, Any]] = {}
    for segment in segment_rows:
        normalized = _normalize_for_match(segment.get("clean_text") or "")
        normalized_segments.append((segment, normalized))
        by_original_id[segment.get("segment_id") or segment.get("id")] = segment

    verified_rules = []
    unverified = []
    for rule in rule_rows:
        probe = _evidence_probe(rule.get("positive_example") or "")
        matched_segment = None
        match_method = ""
        source_id = rule.get("source_segment_id") or ""
        if source_id and source_id in by_original_id:
            candidate = by_original_id[source_id]
            if probe and probe in _normalize_for_match(candidate.get("clean_text") or ""):
                matched_segment = candidate
                match_method = "source_id_and_text"
        if matched_segment is None and probe:
            for segment, normalized in normalized_segments:
                if probe in normalized:
                    matched_segment = segment
                    match_method = "fuzzy_text_search"
                    break

        evidence = rule.get("evidence") if isinstance(rule.get("evidence"), dict) else {}
        verification = {
            "probe": probe,
            "verified_at": utc_now(),
            "source_verified": matched_segment is not None,
            "match_method": match_method,
            "matched_segment_id": (matched_segment or {}).get("segment_id", ""),
            "matched_locator": {
                "work": (matched_segment or {}).get("work_title", rule.get("source_work", "")),
                "chapter": (matched_segment or {}).get("chapter", rule.get("source_chapter", "")),
                "page_start": (matched_segment or {}).get("page_start", ""),
                "page_end": (matched_segment or {}).get("page_end", ""),
            } if matched_segment else {},
        }

        if matched_segment:
            rule["source_work"] = matched_segment.get("work_title") or rule.get("source_work", "")
            rule["source_chapter"] = matched_segment.get("chapter") or rule.get("source_chapter", "")
            rule["source_page"] = source_page_label(matched_segment) or rule.get("source_page", "")
            rule["source_segment_id"] = matched_segment.get("segment_id") or matched_segment.get("id") or source_id

            if rule.get("extraction_method") == "llm_style_analysis":
                support_segments = []
                works = set()
                for segment, normalized in normalized_segments:
                    if probe and probe in normalized:
                        support_segments.append(segment.get("segment_id") or segment.get("id"))
                        works.add(segment.get("work_title") or "")
                support = len(support_segments)
                rule["support_count"] = max(1, support)
                rule["distinct_works"] = len(works)
                if len(works) >= 2 and support >= 3:
                    rule["evidence_level"] = "verified_multi_work"
                    rule["status"] = "verified"
                    rule["confidence"] = min(0.75, 0.45 + 0.05 * support)
                elif support >= 2:
                    rule["evidence_level"] = "verified_single_work"
                    rule["status"] = "candidate"
                    rule["confidence"] = min(0.5, 0.35 + 0.05 * support)
                else:
                    rule["evidence_level"] = "case_only"
                    rule["status"] = "low_confidence"
                    rule["confidence"] = min(float(rule.get("confidence") or 0.25), 0.28)
            evidence["verification"] = verification
            evidence["core_eligible"] = (
                rule.get("status") == "verified"
                and float(rule.get("confidence") or 0) >= min_confidence
            )
            verified_rules.append(rule["rule_code"])
        else:
            verification["reason"] = "未能在训练集原文中定位 positive_example；规则保留为未验证候选，默认不进入核心提示词。"
            evidence["verification"] = verification
            evidence["core_eligible"] = False
            if rule.get("status") != "hypothesis":
                rule["evidence_level"] = "unverified"
                rule["status"] = "unverified"
                rule["confidence"] = min(float(rule.get("confidence") or 0.2), 0.15)
            unverified.append(rule["rule_code"])

        rule["evidence"] = evidence
        with transaction() as conn:
            conn.execute(
                """UPDATE rules SET source_work=?, source_chapter=?, source_page=?, source_segment_id=?,
                   support_count=?, distinct_works=?, evidence_level=?, confidence=?, status=?, evidence=?, updated_at=?
                   WHERE id=?""",
                (
                    rule.get("source_work", ""), rule.get("source_chapter", ""), rule.get("source_page", ""),
                    rule.get("source_segment_id", ""), int(rule.get("support_count") or 0),
                    int(rule.get("distinct_works") or 0), rule.get("evidence_level", ""),
                    float(rule.get("confidence") or 0), rule.get("status", ""),
                    json.dumps(evidence, ensure_ascii=False), utc_now(), rule["id"],
                ),
            )

    # Simple conflict report: same lexical trigger but different targets/actions.
    trigger_groups: dict[str, list[dict[str, Any]]] = {}
    for rule in rule_rows:
        trigger = (rule.get("evidence") or {}).get("modern_span") or ""
        if trigger and rule.get("status") not in {"hypothesis", "unverified"}:
            trigger_groups.setdefault(trigger, []).append(rule)
    conflicts = []
    for trigger, rules in trigger_groups.items():
        targets = {(r.get("evidence") or {}).get("target_span") or r.get("action", "")[:40] for r in rules}
        if len(targets) > 1:
            conflicts.append({
                "trigger": trigger,
                "rule_codes": [r.get("rule_code") for r in rules],
                "note": "同一输入特征对应多个转换方向；运行时应按场景选择，人工校准需确认适用条件。",
            })

    report = {
        "total_rules": len(rule_rows),
        "source_verified": len(verified_rules),
        "unverified": len(unverified),
        "verified_codes": verified_rules,
        "unverified_codes": unverified,
        "conflicts": conflicts,
        "by_status": dict(__import__("collections").Counter(rule.get("status") for rule in rule_rows)),
        "by_evidence_level": dict(__import__("collections").Counter(rule.get("evidence_level") for rule in rule_rows)),
        "note": "回查仅证明例句可在训练集中定位并统计支持范围；不证明规则适用于所有作品、时期或场景。",
        "checked_at": utc_now(),
    }
    store.save_json_artifact(job_id, "rule_verification", "verified-rules.json", rule_rows)
    store.save_json_artifact(job_id, "rule_verification", "rule-verification-report.json", report)
    store.save_text_artifact(
        job_id,
        "rule_verification",
        "rule-verification-report.md",
        "# 规则回查报告\n\n```json\n" + json.dumps(report, ensure_ascii=False, indent=2, default=str)[:30000] + "\n```\n",
    )
    store.update_counts(
        job_id,
        verified_rules=len(verified_rules),
        unverified_rules=len(unverified),
        rule_conflicts=len(conflicts),
    )
    log(job_id, f"规则回查完成：{len(verified_rules)} 条可定位，{len(unverified)} 条未验证，冲突 {len(conflicts)}。")
    return report


def job_config_safe(job_id: str) -> dict[str, Any]:
    job = store.get_job(job_id)
    return json.loads((job or {}).get("config") or "{}")


def step_exemplar_index(job_id: str) -> dict[str, Any]:
    from ..analysis.retrieval import build_index_manifest
    from ..providers.client import embeddings

    pairs = load_pairs(job_id, usable_only=True)
    writer_key = (store.get_job(job_id) or {}).get("writer_key", "")
    max_exemplars = int(job_config_safe(job_id).get("max_exemplars") or 0)
    if max_exemplars:
        pairs = select_diverse(pairs, min(max_exemplars, len(pairs)))
    if not pairs:
        raise RuntimeError("没有可用于样例索引的训练样本对。")
    segments = load_segments(job_id, split="train", active_only=True)
    segment_by_original = {s.get("segment_id") or s.get("id"): s for s in segments}
    ordered_segments = sorted(segments, key=lambda s: (s.get("work_id", ""), int(s.get("page_start") or 0), int(s.get("para_index") or 0)))

    with transaction() as conn:
        conn.execute("DELETE FROM exemplars WHERE job_id=? AND COALESCE(pack_id,'')=''", (job_id,))

    records = []
    for pair in pairs:
        source_segment = segment_by_original.get(pair.get("target_segment_id"), {})
        context_before = ""
        context_after = ""
        if source_segment:
            same_work = [
                s for s in ordered_segments
                if s.get("work_id") == source_segment.get("work_id") and s.get("id") != source_segment.get("id")
            ]
            before = [s for s in same_work if (int(s.get("page_start") or 0), int(s.get("para_index") or 0)) < (
                int(source_segment.get("page_start") or 0), int(source_segment.get("para_index") or 0)
            )]
            after = [s for s in same_work if (int(s.get("page_start") or 0), int(s.get("para_index") or 0)) > (
                int(source_segment.get("page_start") or 0), int(source_segment.get("para_index") or 0)
            )]
            if before:
                context_before = (before[-1].get("clean_text") or "")[-240:]
            if after:
                context_after = (after[0].get("clean_text") or "")[:240:]
        exemplar_id = new_id("ex")
        context_text = f"{context_before}\n【样本段】\n{pair.get('target_text','')}\n{context_after}".strip()
        record = {
            "id": exemplar_id,
            "job_id": job_id,
            "pack_id": "",
            "segment_id": pair.get("target_segment_id", ""),
            "pair_id": pair.get("id", ""),
            "modern_text": pair.get("modern_text", ""),
            "target_text": pair.get("target_text", ""),
            "context_text": context_text[:6000],
            "work_title": pair.get("work_title", ""),
            "chapter": pair.get("chapter", ""),
            "page_start": pair.get("page_start", 0),
            "page_end": pair.get("page_end", 0),
            "scene_tags": pair.get("scene_tags", []),
            "period": (pair.get("metadata") or {}).get("period", ""),
            "genre": (pair.get("metadata") or {}).get("genre", ""),
            "fingerprint": pair.get("fingerprint_target", ""),
            "created_at": utc_now(),
        }
        with transaction() as conn:
            conn.execute(
                """INSERT INTO exemplars(id,job_id,pack_id,segment_id,pair_id,modern_text,target_text,context_text,
                   work_title,chapter,page_start,page_end,scene_tags,period,genre,fingerprint,created_at)
                   VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (
                    exemplar_id, job_id, "", record["segment_id"], record["pair_id"], record["modern_text"],
                    record["target_text"], record["context_text"], record["work_title"], record["chapter"],
                    record["page_start"], record["page_end"], json.dumps(record["scene_tags"], ensure_ascii=False),
                    record["period"], record["genre"], record["fingerprint"], utc_now(),
                ),
            )
        records.append(record)

    # Supplement pair-backed exemplars with additional training-only segments
    # when the budget asks for a larger retrieval library. These remain local
    # synthetic-input/target examples and never use val/test segments.
    exemplar_budget = max_exemplars or 0
    if exemplar_budget and len(records) < exemplar_budget:
        paired_segment_ids = {p.get("target_segment_id") for p in pairs}
        remaining_segments = [
            s for s in ordered_segments
            if (s.get("segment_id") or s.get("id")) not in paired_segment_ids
            and len(s.get("clean_text") or "") >= 180
        ]
        need = exemplar_budget - len(records)
        for source_segment in select_diverse(remaining_segments, min(need, len(remaining_segments))):
            exemplar_id = new_id("ex")
            target_text = source_segment.get("clean_text") or ""
            modern_text = neutralize_for_writer(target_text, writer_key)
            record = {
                "id": exemplar_id,
                "job_id": job_id,
                "pack_id": "",
                "segment_id": source_segment.get("segment_id") or source_segment.get("id", ""),
                "pair_id": "",
                "modern_text": modern_text,
                "target_text": target_text,
                "context_text": target_text[:6000],
                "work_title": source_segment.get("work_title", ""),
                "chapter": source_segment.get("chapter", ""),
                "page_start": source_segment.get("page_start", 0),
                "page_end": source_segment.get("page_end", 0),
                "scene_tags": source_segment.get("scene_tags", []),
                "period": source_segment.get("period", ""),
                "genre": source_segment.get("genre", ""),
                "fingerprint": source_segment.get("fingerprint", ""),
                "created_at": utc_now(),
            }
            with transaction() as conn:
                conn.execute(
                    """INSERT INTO exemplars(id,job_id,pack_id,segment_id,pair_id,modern_text,target_text,context_text,
                       work_title,chapter,page_start,page_end,scene_tags,period,genre,fingerprint,created_at)
                       VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (
                        exemplar_id, job_id, "", record["segment_id"], "", modern_text,
                        target_text, record["context_text"], record["work_title"], record["chapter"],
                        record["page_start"], record["page_end"], json.dumps(record["scene_tags"], ensure_ascii=False),
                        record["period"], record["genre"], record["fingerprint"], utc_now(),
                    ),
                )
            records.append(record)

    manifest = build_index_manifest(records)
    vectors = {}
    embedding_backend = "local_lexical_v1"
    embedding_model = ""
    try:
        for start in range(0, len(records), 64):
            batch = records[start : start + 64]
            batch_vectors, info = embeddings(
                [item["modern_text"][:4000] for item in batch],
                job_type="training",
                job_id=job_id,
            )
            if batch_vectors:
                embedding_backend = info.get("backend", "cloud_embedding")
                embedding_model = info.get("model", "")
                for item, vector in zip(batch, batch_vectors):
                    vectors[item["id"]] = vector
        if vectors:
            manifest["backend"] = "hybrid_embedding_lexical"
            manifest["embedding_model"] = embedding_model
            manifest["vectors"] = vectors
        else:
            manifest["embedding_note"] = "未配置可用嵌入模型或调用失败；已使用本地词法检索降级。"
    except Exception as exc:
        manifest["embedding_note"] = f"嵌入初始化失败，已使用本地检索：{str(exc)[:300]}"

    index_path = store.step_dir(job_id, "exemplar_index") / "retrieval-index.json"
    store.save_json_artifact(job_id, "exemplar_index", "retrieval-index.json", manifest)
    exemplars_path = store.step_dir(job_id, "exemplar_index") / "exemplars.jsonl"
    with exemplars_path.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False, default=str) + "\n")
    artifacts = store.step_artifacts(job_id, "exemplar_index")
    artifacts["exemplars.jsonl"] = str(exemplars_path)
    update_step(job_id, "exemplar_index", artifacts=artifacts)
    store.update_counts(job_id, exemplar_count=len(records), retrieval_backend=manifest.get("backend"))
    log(job_id, f"样例索引完成：{len(records)} 条训练样例，检索后端 {manifest.get('backend')}。")
    return {"exemplars": len(records), "backend": manifest.get("backend")}


def step_pack_generation(job_id: str) -> dict[str, Any]:
    from .packager import build_pack

    pack = build_pack(job_id, status="calibrating", set_current=True)
    store.update_counts(job_id, current_pack_version=pack.get("version"))
    return {"pack_id": pack["id"], "version": pack["version"], "path": pack["root_path"]}


def step_validation(job_id: str) -> dict[str, Any]:
    from .evaluator import run_evaluation
    from .packager import build_pack

    job = store.get_job(job_id)
    pack_id = (job or {}).get("current_pack_id") or ""
    if not pack_id:
        raise RuntimeError("尚未生成风格包，无法运行验证集校准。")
    report = run_evaluation(job_id, pack_id, split="val", kind="validation")
    # Freeze a version that includes the validation report; the pre-report build remains on disk.
    pack = build_pack(job_id, status="awaiting_confirmation", set_current=True, include_reports=True)
    with transaction() as conn:
        conn.execute("UPDATE packs SET status='superseded_by_report' WHERE job_id=? AND id!=?", (job_id, pack["id"]))
    log(job_id, f"验证报告已并入候选风格包 {pack['version']}。")
    return {"report_summary": report.get("summary", {}), "candidate_pack_id": pack["id"], "version": pack["version"]}


STEP_FUNCTIONS: dict[str, Callable[[str], Any]] = {
    "snapshot_clean": step_snapshot_clean,
    "split_leakage": step_split_leakage,
    "statistics": step_statistics,
    "pseudo_pairs": step_pseudo_pairs,
    "rule_extraction": step_rule_extraction,
    "rule_verification": step_rule_verification,
    "exemplar_index": step_exemplar_index,
    "pack_generation": step_pack_generation,
    "validation_calibration": step_validation,
}


def run_pipeline(job_id: str) -> dict[str, Any]:
    store.init_steps(job_id)
    job = store.get_job(job_id)
    if not job:
        raise FileNotFoundError(job_id)
    update_job(job_id, status="running", error="", started_at=job.get("started_at") or utc_now())
    steps = store.get_steps(job_id)
    total = len(store.STEP_DEFS)
    try:
        for step in steps:
            key = step["step_key"]
            if key == "final_test":
                continue
            if step.get("status") == "completed":
                continue
            _check_cancel(job_id)
            label = step.get("label") or key
            update_job(job_id, stage=key, status="running")
            update_step(job_id, key, status="running", error="", increment_attempt=True)
            log(job_id, f"开始步骤：{label}（{key}）")
            function = STEP_FUNCTIONS.get(key)
            if not function:
                raise RuntimeError(f"未实现的训练步骤：{key}")
            try:
                result = function(job_id) or {}
            except ModelNotConfiguredError as exc:
                update_step(job_id, key, status="waiting", error=str(exc))
                update_job(job_id, status="waiting_config", stage=key, error=str(exc))
                log(job_id, f"等待模型配置：{exc}", "warning")
                return {"status": "waiting_config", "step": key, "error": str(exc)}
            except JobCancelled as exc:
                update_step(job_id, key, status="pending", error=str(exc))
                update_job(job_id, status="cancelled", stage=key, error=str(exc))
                log(job_id, "任务已取消，已完成产物保留。", "warning")
                return {"status": "cancelled", "step": key}
            except Exception as exc:
                import traceback

                detail = traceback.format_exc(limit=8)
                update_step(job_id, key, status="failed", error=str(exc), stats={"traceback": detail[-4000:]})
                update_job(job_id, status="failed", stage=key, error=str(exc)[:3000])
                log(job_id, f"步骤失败 {key}: {exc}", "error")
                raise
            update_step(job_id, key, status="completed", progress=1.0)
            order = step.get("step_order") or 1
            update_job(job_id, progress=round(order / total, 3))
            log(job_id, f"完成步骤：{label}")
        update_job(job_id, status="awaiting_confirmation", stage="validation_calibration", progress=0.9)
        log(job_id, "训练流水线与验证校准已完成，等待人工复核、冻结最终测试与发布。")
        return {"status": "awaiting_confirmation", "job_id": job_id}
    except Exception as exc:
        # State already recorded at the failing step; keep job failed for resume.
        if (store.get_job(job_id) or {}).get("status") not in {"cancelled", "waiting_config"}:
            update_job(job_id, status="failed", error=str(exc)[:3000])
        raise


def reset_for_calibration(job_id: str, feedback: dict[str, Any] | None = None, *, acknowledge_test_reuse: bool = False) -> dict[str, Any]:
    job = store.get_job(job_id)
    if not job:
        raise FileNotFoundError(job_id)
    if job.get("test_locked") and not acknowledge_test_reuse:
        raise RuntimeError("最终测试已运行；若根据测试结果修改规则，同一测试不能再称为未见数据成绩。如确需继续，请显式确认测试集复用局限，并准备新的独立测试集。")
    if job.get("test_locked") and acknowledge_test_reuse:
        update_job(job_id, test_used_for_tuning=1)
    if feedback:
        store.save_json_artifact(job_id, "validation_calibration", "human-calibration-feedback.json", feedback)
    with transaction() as conn:
        conn.execute(
            "UPDATE job_steps SET status='pending', error='', finished_at=NULL WHERE job_id=? AND step_key IN ('pack_generation','validation_calibration')",
            (job_id,),
        )
        conn.execute(
            "UPDATE packs SET status='superseded_by_calibration' WHERE job_id=? AND status IN ('awaiting_confirmation','calibrating')",
            (job_id,),
        )
    update_job(job_id, status="draft", stage="pack_generation", error="")
    return {"reset": ["pack_generation", "validation_calibration"], "job_id": job_id}


def freeze_and_run_final_test(job_id: str, *, case_limit: int | None = None) -> dict[str, Any]:
    from .evaluator import run_evaluation

    job = store.get_job(job_id)
    if not job:
        raise FileNotFoundError(job_id)
    existing_final = store.load_job_json_artifact(job_id, "final_test", "final-test-report.json", None)
    if existing_final:
        raise RuntimeError("该候选版本已在最终测试集上运行过一次；系统阻止重复刷分。若修改规则，请创建新版本并准备新的独立测试集，或明确记录测试集复用局限。")
    pack_id = job.get("current_pack_id") or ""
    if not pack_id:
        raise RuntimeError("没有可冻结的候选风格包。")
    validation = store.load_job_json_artifact(job_id, "validation_calibration", "validation-report.json", None)
    if not validation:
        raise RuntimeError("请先完成验证集校准，再冻结候选并运行最终测试。")

    update_job(job_id, test_locked=1, status="running", stage="final_test", error="")
    with transaction() as conn:
        conn.execute("UPDATE packs SET test_locked=1, status='frozen_for_test' WHERE id=?", (pack_id,))
        conn.execute(
            "UPDATE job_steps SET status='running', error='', attempts=attempts+1, started_at=? WHERE job_id=? AND step_key='final_test'",
            (utc_now(), job_id),
        )
    try:
        report = run_evaluation(job_id, pack_id, split="test", kind="final_test", case_limit=case_limit)
    except Exception as exc:
        update_step(job_id, "final_test", status="failed", error=str(exc))
        update_job(job_id, status="failed", stage="final_test", error=str(exc)[:3000])
        raise
    update_step(job_id, "final_test", status="completed", progress=1.0)
    update_job(job_id, status="awaiting_confirmation", stage="final_test", progress=1.0)
    with transaction() as conn:
        conn.execute("UPDATE packs SET status='tested_awaiting_publish' WHERE id=?", (pack_id,))
    return report


def publish_release(job_id: str, *, version: str = "", confirm: bool = True) -> dict[str, Any]:
    from .packager import build_pack

    if not confirm:
        raise RuntimeError("发布必须由用户显式确认。")
    job = store.get_job(job_id)
    if not job:
        raise FileNotFoundError(job_id)
    final_report = store.load_job_json_artifact(job_id, "final_test", "final-test-report.json", None)
    if not final_report:
        raise RuntimeError("尚未完成最终测试评估，不能发布风格包。")
    pack = build_pack(job_id, status="published", version=version, set_current=True, include_reports=True)
    with transaction() as conn:
        conn.execute("UPDATE packs SET published_at=? WHERE id=?", (utc_now(), pack["id"]))
        conn.execute(
            "UPDATE packs SET status='deprecated' WHERE pack_key=? AND id!=? AND status='published'",
            (pack["pack_key"], pack["id"]),
        )
        conn.execute("UPDATE training_jobs SET status='published', finished_at=? WHERE id=?", (utc_now(), job_id))
    from ..translation.runtime import clear_cache

    clear_cache()
    log(job_id, f"用户确认发布风格包 {pack['pack_key']}@{pack['version']}（{pack['id']}）。")
    return pack
