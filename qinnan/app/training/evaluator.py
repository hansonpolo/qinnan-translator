from __future__ import annotations

import json
import random
from typing import Any

from ..analysis.features import split_sentences
from ..analysis.metrics import evaluate_output
from ..db import transaction
from ..model_io import extract_translation, parse_json_loose
from ..providers.client import chat_completion, get_config
from ..providers.errors import ModelNotConfiguredError
from ..analysis.normalizer import NORMALIZER_VERSION, local_modernize, neutralize_for_writer
from ..analysis.mining import page_label as source_page_label
from ..translation.runtime import baseline_translate, load_pack_bundle, style_transfer
from ..util import new_id, utc_now
from . import store
from .prompts import EVALUATION_JUDGE_SYSTEM, TRANSCRIPTION_SYSTEM, transcription_user_prompt


def _chunk_text(text: str, max_chars: int = 1100) -> list[str]:
    text = (text or "").strip()
    if len(text) <= max_chars:
        return [text] if text else []
    chunks = []
    buffer = ""
    for sentence in split_sentences(text):
        if len(buffer) + len(sentence) > max_chars and buffer:
            chunks.append(buffer.strip())
            buffer = sentence
        else:
            buffer += sentence
    if buffer.strip():
        chunks.append(buffer.strip())
    return chunks


def _segments_for_split(job_id: str, split: str) -> list[dict[str, Any]]:
    with transaction() as conn:
        rows = [dict(row) for row in conn.execute(
            "SELECT * FROM job_segments WHERE job_id=? AND split=? AND include=1 ORDER BY file_id, work_id, page_start, para_index",
            (job_id, split),
        ).fetchall()]
    for row in rows:
        try:
            row["scene_tags"] = json.loads(row.get("scene_tags") or "[]")
        except json.JSONDecodeError:
            row["scene_tags"] = []
        try:
            row["metadata"] = json.loads(row.get("metadata") or "{}")
        except json.JSONDecodeError:
            row["metadata"] = {}
    return rows


def assert_pack_isolation(pack_id: str, job_id: str, split: str) -> dict[str, Any]:
    segment_ids = set()
    for segment in _segments_for_split(job_id, split):
        segment_ids.add(segment.get("segment_id") or segment.get("id"))
        segment_ids.add(segment.get("id"))
    if not segment_ids:
        return {"checked": 0, "exemplar_leaks": [], "rule_leaks": []}
    with transaction() as conn:
        exemplar_rows = conn.execute(
            "SELECT id, segment_id FROM exemplars WHERE pack_id=?", (pack_id,)
        ).fetchall()
        rule_rows = conn.execute(
            "SELECT id, rule_code, source_segment_id FROM rules WHERE pack_id=?", (pack_id,)
        ).fetchall()
    exemplar_leaks = [dict(row) for row in exemplar_rows if row["segment_id"] in segment_ids]
    rule_leaks = [dict(row) for row in rule_rows if row["source_segment_id"] in segment_ids]
    if exemplar_leaks or rule_leaks:
        raise RuntimeError(
            f"隔离断言失败：{split} 集内容进入风格包索引或规则出处（样例 {len(exemplar_leaks)}，规则 {len(rule_leaks)}）。"
            "已停止评估以避免数据泄漏。"
        )
    return {
        "checked_segments": len(segment_ids),
        "exemplar_count": len(exemplar_rows),
        "rule_count": len(rule_rows),
        "exemplar_leaks": [],
        "rule_leaks": [],
    }


def _transcribe_for_eval(
    job_id: str,
    text: str,
    locator: dict[str, Any],
    config: dict[str, Any],
    *,
    stage: str,
) -> dict[str, Any]:
    try:
        response = chat_completion(
            "modern_transcription",
            [
                {"role": "system", "content": TRANSCRIPTION_SYSTEM},
                {"role": "user", "content": transcription_user_prompt(text, locator=locator)},
            ],
            job_type="evaluation",
            job_id=job_id,
            ref_id=str(locator.get("segment_id") or ""),
            stage=stage,
            config_id=config.get("modern_transcription_config_id", ""),
        )
        modern = extract_translation(response["text"], ["现代中文", "translation", "output"])
        return {
            "text": modern,
            "model": response["model"],
            "config_id": response["config_id"],
            "call_id": response["call_id"],
            "is_generative": 1,
            "method": "chat_completion",
        }
    except ModelNotConfiguredError:
        if not config.get("allow_local_normalizer"):
            raise
        job_row = store.get_job(job_id) or {}
        writer_key = job_row.get("writer_key", "")
        return {
            "text": neutralize_for_writer(text, writer_key),
            "model": "lu-xun-neutralizer-v1" if writer_key == "lu_xun" else NORMALIZER_VERSION,
            "config_id": "",
            "call_id": "",
            "is_generative": 0,
            "method": "local_rule_normalizer_for_evaluation",
        }


def _create_run(
    *,
    job_id: str,
    pack_id: str,
    kind: str,
    split: str,
    config: dict[str, Any],
) -> str:
    run_id = new_id("eval")
    with transaction() as conn:
        conn.execute(
            """INSERT INTO evaluation_runs(id,job_id,pack_id,kind,status,split,config,model_roles,created_at)
               VALUES(?,?,?,?,?,?,?,?,?)""",
            (
                run_id,
                job_id,
                pack_id,
                kind,
                "running",
                split,
                json.dumps(config, ensure_ascii=False),
                json.dumps({"note": "每次生成均为无会话历史的独立 API 请求；评价模型仅作辅助。"}, ensure_ascii=False),
                utc_now(),
            ),
        )
    return run_id


def _judge_case(
    job_id: str,
    case_index: int,
    input_text: str,
    reference_text: str,
    arm_outputs: dict[str, str],
    config: dict[str, Any],
) -> dict[str, Any] | None:
    eval_config = get_config(config_id=config.get("evaluation_config_id", ""), role="evaluation")
    if not eval_config:
        return None
    labels = list(arm_outputs.keys())
    random.Random(f"{job_id}-{case_index}").shuffle(labels)
    anonymized = {chr(65 + i): arm_outputs[arm] for i, arm in enumerate(labels)}
    mapping = {chr(65 + i): arm for i, arm in enumerate(labels)}
    user_content = (
        f"普通中文输入：\n{input_text[:3000]}\n\n"
        f"作家真实参考译文（仅用于评价，不得复制到候选）：\n{reference_text[:3000]}\n\n"
        + "\n\n".join(f"候选 {label}：\n{text[:2500]}" for label, text in anonymized.items())
        + "\n\n请输出 JSON，键为候选标签 A/B/C...，值包含 style/fidelity/scene_fit/consistency 0-5 分、reason 和 failure_cases。"
    )
    try:
        response = chat_completion(
            "evaluation",
            [
                {"role": "system", "content": EVALUATION_JUDGE_SYSTEM},
                {"role": "user", "content": user_content},
            ],
            job_type="evaluation",
            job_id=job_id,
            ref_id=f"case-{case_index}",
            stage="llm_judge",
            config_id=config.get("evaluation_config_id", ""),
        )
        parsed = parse_json_loose(response["text"])
        scores = parsed.get("scores", parsed) if isinstance(parsed, dict) else parsed
        mapped = {}
        for label, arm in mapping.items():
            value = scores.get(label) if isinstance(scores, dict) else None
            if isinstance(value, dict):
                mapped[arm] = value
        generator_config = get_config(role="stylistic_translation")
        same_model = bool(
            generator_config and eval_config.get("model") == generator_config.get("model")
            and eval_config.get("base_url") == generator_config.get("base_url")
        )
        return {
            "call_id": response["call_id"],
            "model": response["model"],
            "mapping": mapping,
            "scores_by_arm": mapped,
            "same_model_as_generator": same_model,
            "note": "评价模型仅为辅助；不得替代本地指标与人工盲评。",
        }
    except Exception as exc:
        return {"error": str(exc)[:800]}


def run_evaluation(
    job_id: str,
    pack_id: str,
    *,
    split: str = "val",
    kind: str = "validation",
    case_limit: int | None = None,
) -> dict[str, Any]:
    job = store.get_job(job_id)
    if not job:
        raise FileNotFoundError(job_id)
    config = json.loads(job.get("config") or "{}")
    step_key = "validation_calibration" if kind == "validation" else "final_test"
    isolation = assert_pack_isolation(pack_id, job_id, split)
    bundle = load_pack_bundle(pack_id)
    pack_row = bundle["row"]
    writer_name = pack_row.get("writer_name") or job.get("writer_name", "")

    if case_limit is None:
        case_limit = int(config.get("validation_case_limit" if kind == "validation" else "final_case_limit") or (12 if kind == "validation" else 30))
    segments = _segments_for_split(job_id, split)
    chunks = []
    for segment in segments:
        for chunk_index, text in enumerate(_chunk_text(segment.get("clean_text") or "")):
            chunks.append({"segment": segment, "text": text, "chunk_index": chunk_index})
            if case_limit and len(chunks) >= case_limit:
                break
        if case_limit and len(chunks) >= case_limit:
            break
    if not chunks:
        raise RuntimeError(f"{split} 集没有可用于评估的有效段落。")

    run_id = _create_run(job_id=job_id, pack_id=pack_id, kind=kind, split=split, config=config)
    case_results = []
    arm_names = ["plain", "bare", "generic", "pack"]
    if config.get("other_pack_id"):
        arm_names.append("other_pack")

    for case_index, item in enumerate(chunks, start=1):
        if job.get("status") in {"cancelling", "cancelled"}:
            raise RuntimeError("评估已取消。")
        segment = item["segment"]
        target_text = item["text"]
        locator = {
            "work": segment.get("work_title", ""),
            "chapter": segment.get("chapter", ""),
            "page": source_page_label(segment),
            "segment_id": segment.get("segment_id") or segment.get("id"),
            "chunk_index": item["chunk_index"],
        }
        transcription = _transcribe_for_eval(
            job_id, target_text, locator, config,
            stage=f"{kind}_transcription",
        )
        modern_text = transcription["text"]
        if not modern_text.strip():
            raise RuntimeError(f"{split} 集第 {case_index} 个案例的普通中文转写为空；请检查模型或启用本地降级后重试。")

        with transaction() as conn:
            case_id = new_id("case")
            conn.execute(
                """INSERT INTO evaluation_cases(id,run_id,case_index,split,input_text,reference_text,
                   source_segment_id,source_locator,metrics,created_at)
                   VALUES(?,?,?,?,?,?,?,?,?,?)""",
                (
                    case_id, run_id, case_index, split, modern_text, target_text,
                    locator["segment_id"], json.dumps(locator, ensure_ascii=False), "{}", utc_now(),
                ),
            )

        arm_outputs: dict[str, dict[str, Any]] = {}
        # Plain baseline is the ordinary Chinese intermediate text itself.
        arm_outputs["plain"] = {
            "text": modern_text,
            "model_name": transcription.get("model", "ordinary_chinese"),
            "model_config_id": transcription.get("config_id", ""),
            "call_id": transcription.get("call_id", ""),
            "pack_id": "",
            "retrieved_rule_ids": [],
            "retrieved_exemplar_ids": [],
            "generation_method": transcription.get("method", ""),
        }

        for arm in ("bare", "generic"):
            try:
                result = baseline_translate(
                    arm=arm,
                    writer_name=writer_name,
                    modern_text=modern_text,
                    job_id=job_id,
                    ref_id=f"{run_id}:{case_id}:{arm}",
                    config_id=config.get("stylistic_translation_config_id", ""),
                    pack_id=pack_id,
                )
                arm_outputs[arm] = {
                    "text": result["text"], "model_name": result["model"], "model_config_id": result["config_id"],
                    "call_id": result["call_id"], "pack_id": "", "retrieved_rule_ids": [],
                    "retrieved_exemplar_ids": [], "generation_method": "chat_completion",
                }
            except Exception as exc:
                arm_outputs[arm] = {"text": "", "error": str(exc)[:1500], "model_name": "", "pack_id": ""}

        try:
            result = style_transfer(
                pack_id=pack_id,
                modern_text=modern_text,
                job_id=job_id,
                ref_id=f"{run_id}:{case_id}:pack",
                locator=json.dumps(locator, ensure_ascii=False),
                glossary={},
                context_summary="",
                config_id=config.get("stylistic_translation_config_id", ""),
                job_type="evaluation",
                stage=f"{kind}_pack_style",
            )
            arm_outputs["pack"] = {
                "text": result["text"], "model_name": result["model"], "model_config_id": result["config_id"],
                "call_id": result["call_id"], "pack_id": pack_id,
                "pack_version": result.get("pack_version", ""),
                "retrieved_rule_ids": [r.get("rule_code") for r in result.get("rules", [])],
                "retrieved_exemplar_ids": [e.get("exemplar_id") for e in result.get("exemplars", [])],
                "retrieval": {"rules": result.get("rules", []), "exemplars": result.get("exemplars", [])},
                "consistency": {"retention": result.get("retention"), "forbidden_hits": result.get("forbidden_hits"), "scenes": result.get("scenes")},
                "generation_method": "pack_two_stage_second_phase",
            }
        except Exception as exc:
            arm_outputs["pack"] = {"text": "", "error": str(exc)[:1500], "model_name": "", "pack_id": pack_id}

        if config.get("other_pack_id"):
            try:
                other = style_transfer(
                    pack_id=config["other_pack_id"], modern_text=modern_text, job_id=job_id,
                    ref_id=f"{run_id}:{case_id}:other_pack", job_type="evaluation",
                    stage=f"{kind}_other_pack_style",
                    config_id=config.get("stylistic_translation_config_id", ""),
                )
                arm_outputs["other_pack"] = {
                    "text": other["text"], "model_name": other["model"], "pack_id": config["other_pack_id"],
                    "call_id": other["call_id"], "retrieved_rule_ids": [r.get("rule_code") for r in other.get("rules", [])],
                    "retrieved_exemplar_ids": [e.get("exemplar_id") for e in other.get("exemplars", [])],
                    "generation_method": "other_pack",
                }
            except Exception as exc:
                arm_outputs["other_pack"] = {"text": "", "error": str(exc)[:1200], "pack_id": config.get("other_pack_id")}

        judge = None
        successful_texts = {arm: data.get("text", "") for arm, data in arm_outputs.items() if data.get("text")}
        if len(successful_texts) >= 2:
            judge = _judge_case(job_id, case_index, modern_text, target_text, successful_texts, config)

        outputs_for_report = []
        with transaction() as conn:
            for arm, data in arm_outputs.items():
                text = data.get("text", "")
                metrics = {}
                if text:
                    metrics = evaluate_output(
                        input_text=modern_text,
                        output_text=text,
                        reference_text=target_text,
                        rules=bundle.get("rules", []),
                        glossary={},
                        pack_stats=bundle.get("profile") or {},
                    )
                    if judge and judge.get("scores_by_arm", {}).get(arm):
                        metrics["llm_judge"] = judge["scores_by_arm"][arm]
                output_id = new_id("out")
                conn.execute(
                    """INSERT INTO evaluation_outputs(id,case_id,run_id,arm,text,model_config_id,model_name,pack_id,
                       retrieved_rule_ids,retrieved_exemplar_ids,metrics,call_id,error,created_at)
                       VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (
                        output_id, case_id, run_id, arm, text, data.get("model_config_id", ""),
                        data.get("model_name", ""), data.get("pack_id", ""),
                        json.dumps(data.get("retrieved_rule_ids", []), ensure_ascii=False),
                        json.dumps(data.get("retrieved_exemplar_ids", []), ensure_ascii=False),
                        json.dumps(metrics, ensure_ascii=False), data.get("call_id", ""),
                        data.get("error", ""), utc_now(),
                    ),
                )
                outputs_for_report.append({
                    "output_id": output_id, "arm": arm, "text": text, "metrics": metrics,
                    "error": data.get("error", ""), "model_name": data.get("model_name", ""),
                    "pack_id": data.get("pack_id", ""), "pack_version": data.get("pack_version", pack_row.get("version")),
                    "retrieved_rule_ids": data.get("retrieved_rule_ids", []),
                    "retrieved_exemplar_ids": data.get("retrieved_exemplar_ids", []),
                    "generation_method": data.get("generation_method", ""),
                    "retrieval": data.get("retrieval", {}),
                    "consistency": data.get("consistency", {}),
                })
            conn.execute(
                "UPDATE evaluation_cases SET metrics=? WHERE id=?",
                (json.dumps({"judge": judge, "locator": locator}, ensure_ascii=False), case_id),
            )

        case_results.append({
            "case_id": case_id,
            "case_index": case_index,
            "input_text": modern_text,
            "reference_text": target_text,
            "source_locator": locator,
            "outputs": outputs_for_report,
            "judge": judge,
        })
        store.update_step(
            job_id,
            step_key,
            progress=round(case_index / max(1, len(chunks)), 3),
            stats={"cases_done": case_index, "cases_total": len(chunks), "run_id": run_id},
        )

    report = _aggregate_report(
        job_id=job_id,
        run_id=run_id,
        pack_id=pack_id,
        pack_row=pack_row,
        split=split,
        kind=kind,
        isolation=isolation,
        cases=case_results,
        config=config,
        test_used_for_tuning=bool(job.get("test_used_for_tuning")),
    )
    filename = "validation-report.json" if kind == "validation" else "final-test-report.json"
    store.save_json_artifact(job_id, step_key, filename, report)
    cases_path = store.step_dir(job_id, step_key) / ("validation-cases.jsonl" if kind == "validation" else "final-test-cases.jsonl")
    with cases_path.open("w", encoding="utf-8") as handle:
        for case in case_results:
            handle.write(json.dumps(case, ensure_ascii=False, default=str) + "\n")
    artifacts = store.step_artifacts(job_id, step_key)
    artifacts[cases_path.name] = str(cases_path)
    store.update_step(job_id, step_key, artifacts=artifacts)
    with transaction() as conn:
        conn.execute(
            "UPDATE evaluation_runs SET status='completed', summary=?, report_path=?, finished_at=? WHERE id=?",
            (json.dumps(report.get("summary", {}), ensure_ascii=False), str(store.step_dir(job_id, step_key) / filename), utc_now(), run_id),
        )
    return report


def _avg(values: list[float]) -> float:
    values = [value for value in values if value is not None]
    return round(sum(values) / len(values), 3) if values else 0.0


def _aggregate_report(
    *,
    job_id: str,
    run_id: str,
    pack_id: str,
    pack_row: dict[str, Any],
    split: str,
    kind: str,
    isolation: dict[str, Any],
    cases: list[dict[str, Any]],
    config: dict[str, Any],
    test_used_for_tuning: bool = False,
) -> dict[str, Any]:
    arm_names = []
    for case in cases:
        for output in case.get("outputs", []):
            if output.get("arm") not in arm_names:
                arm_names.append(output.get("arm"))
    arm_stats: dict[str, Any] = {}
    all_outputs_by_arm: dict[str, list[dict[str, Any]]] = {arm: [] for arm in arm_names}
    for case in cases:
        for output in case.get("outputs", []):
            all_outputs_by_arm.setdefault(output["arm"], []).append({**output, "case_index": case["case_index"], "locator": case["source_locator"]})

    for arm, outputs in all_outputs_by_arm.items():
        successful = [item for item in outputs if item.get("text")]
        scores = [float((item.get("metrics") or {}).get("automated_score") or 0) for item in successful]
        marker = [float((item.get("metrics") or {}).get("marker_cosine_to_reference") or 0) for item in successful]
        bigram = [float(((item.get("metrics") or {}).get("char_bigram_f1") or {}).get("f1") or 0) for item in successful]
        retention = [float(((item.get("metrics") or {}).get("content_retention") or {}).get("score") or 0) for item in successful]
        forbidden = [len((item.get("metrics") or {}).get("forbidden_hits") or []) for item in successful]
        length_ratio = [float((item.get("metrics") or {}).get("length_ratio_to_input") or 0) for item in successful]
        rule_hits = sum(((item.get("metrics") or {}).get("rule_evidence") or {}).get("hit_count", 0) for item in successful)
        rule_misses = sum(((item.get("metrics") or {}).get("rule_evidence") or {}).get("miss_count", 0) for item in successful)
        models = sorted({item.get("model_name") for item in successful if item.get("model_name")})
        packs = sorted({item.get("pack_version") for item in successful if item.get("pack_version")})
        retrieved_rules = {}
        retrieved_exemplars = {}
        for item in successful:
            for code in item.get("retrieved_rule_ids") or []:
                retrieved_rules[code] = retrieved_rules.get(code, 0) + 1
            for exemplar_id in item.get("retrieved_exemplar_ids") or []:
                retrieved_exemplars[exemplar_id] = retrieved_exemplars.get(exemplar_id, 0) + 1
        arm_stats[arm] = {
            "case_count": len(outputs),
            "successful_count": len(successful),
            "error_count": len(outputs) - len(successful),
            "mean_automated_score": _avg(scores),
            "mean_marker_cosine_to_reference": _avg(marker),
            "mean_char_bigram_f1": _avg(bigram),
            "mean_content_retention": _avg(retention),
            "mean_forbidden_hits": _avg([float(x) for x in forbidden]),
            "mean_length_ratio": _avg(length_ratio),
            "rule_evidence_hits": rule_hits,
            "rule_evidence_misses": rule_misses,
            "models": models,
            "pack_versions": packs,
            "top_retrieved_rules": dict(sorted(retrieved_rules.items(), key=lambda x: x[1], reverse=True)[:20]),
            "retrieved_exemplar_count": len(retrieved_exemplars),
        }

    pack_score = (arm_stats.get("pack") or {}).get("mean_automated_score", 0)
    deltas = {}
    for baseline_arm in ("plain", "bare", "generic", "other_pack"):
        if baseline_arm in arm_stats:
            deltas[f"pack_minus_{baseline_arm}"] = round(
                pack_score - arm_stats[baseline_arm].get("mean_automated_score", 0), 3
            )

    failure_cases = []
    for case in cases:
        for output in case.get("outputs", []):
            if output.get("arm") != "pack":
                continue
            metrics = output.get("metrics") or {}
            retention = metrics.get("content_retention") or {}
            reasons = []
            if output.get("error"):
                reasons.append(f"生成失败：{output['error'][:300]}")
            if retention.get("score", 1) < 0.6:
                reasons.append("内容保留分偏低，可能存在人物/数字/术语漂移。")
            if retention.get("missing_numbers"):
                reasons.append(f"数字缺失：{retention['missing_numbers'][:5]}")
            if retention.get("term_issues"):
                reasons.append("称谓/术语一致性问题。")
            if metrics.get("forbidden_hits"):
                reasons.append("命中机械古雅/翻译腔等反面模式。")
            ratio = metrics.get("length_ratio_to_input") or 1
            if ratio < 0.45 or ratio > 3.0:
                reasons.append(f"长度比异常（{ratio}），可能过度删改或扩写。")
            rule_misses = (metrics.get("rule_evidence") or {}).get("miss_count", 0)
            if rule_misses >= 3:
                reasons.append(f"多条规则词形证据未命中（{rule_misses}），需人工判断是否为合理变化。")
            if reasons:
                failure_cases.append({
                    "case_index": case.get("case_index"),
                    "locator": case.get("source_locator"),
                    "output_id": output.get("output_id"),
                    "reasons": reasons,
                    "input_excerpt": (case.get("input_text") or "")[:500],
                    "reference_excerpt": (case.get("reference_text") or "")[:500],
                    "output_excerpt": (output.get("text") or "")[:800],
                    "retrieved_rule_ids": output.get("retrieved_rule_ids", []),
                    "retrieved_exemplar_ids": output.get("retrieved_exemplar_ids", []),
                })

    summary = {
        "kind": kind,
        "split": split,
        "case_count": len(cases),
        "arm_stats": arm_stats,
        "deltas": deltas,
        "failure_case_count": len(failure_cases),
        "isolation": isolation,
        "evaluation_model_configured": bool(get_config(config_id=config.get("evaluation_config_id", ""), role="evaluation")),
        "independent_session": "所有生成/评价请求均为无共享聊天历史的独立 API 调用；可另配评价模型。",
        "human_blind_review_required": True,
        "auto_metrics_note": "自动指标仅用于辅助筛查，不能作为唯一评估或发布依据；必须保留人工盲评与失败案例复核。",
        "test_set_reuse_warning": (
            "最终测试集原则上只在风格包冻结后运行一次。若查看结果后再改规则/参数，同一测试成绩不能再称为未见数据泛化结果。"
            if kind == "final_test" else "验证集可用于迭代校准；不得将最终测试集用于规则生成或参数调整。"
        ),
        "test_used_for_tuning": bool(test_used_for_tuning),
        "pack_id": pack_id,
        "pack_version": pack_row.get("version"),
        "component_hash": pack_row.get("component_hash"),
        "run_id": run_id,
        "generated_at": utc_now(),
    }
    report = {
        "summary": summary,
        "cases": cases,
        "failure_cases": failure_cases,
        "methodology": {
            "plain": "普通中文中间文本/无风格包基线",
            "bare": "裸模型直接模仿作家，不加载规则与样例",
            "generic": "通用文学化/浅文言改写，不使用作家证据",
            "pack": "加载指定版本风格包，执行场景检索、规则选择与反面约束",
            "other_pack": "可选：其他作家风格包对照，检查泛化古典腔/文艺腔",
            "metrics": "字符 bigram F1、标记分布余弦、长度比、内容保留、规则词形证据、禁用模式；均为辅助指标。",
        },
    }
    store.update_counts(
        job_id,
        **{
            f"{kind}_cases": len(cases),
            f"{kind}_failures": len(failure_cases),
            f"{kind}_pack_score": pack_score,
        },
    )
    store.log(job_id, f"{kind} 评估完成：{len(cases)} 例，失败/风险案例 {len(failure_cases)}。")
    return report
