from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import FileResponse

from .. import jobs_manager
from ..config import JOB_DIR
from ..db import transaction
from ..training import runner, store
from ..training.estimate import estimate_training
from ..util import new_id, utc_now


router = APIRouter(prefix="/api/training", tags=["training"])

JSON_FIELDS = ("config", "scope", "counts")


def _parse(row: dict[str, Any], fields: tuple[str, ...] = JSON_FIELDS) -> dict[str, Any]:
    for field in fields:
        if field in row and isinstance(row[field], str):
            try:
                row[field] = json.loads(row[field] or ("{}" if field != "scope" else "{}"))
            except json.JSONDecodeError:
                pass
    return row


def _writer_key(name: str, supplied: str = "") -> str:
    if supplied:
        key = re.sub(r"[^a-zA-Z0-9_\-]+", "_", supplied.strip().lower())[:48].strip("_-")
        if key:
            return key
    if name.strip() == "林纾":
        return "lin_shu"
    import hashlib

    return "writer_" + hashlib.sha1(name.strip().encode("utf-8")).hexdigest()[:10]


@router.post("/estimate")
async def estimate(request: Request) -> dict[str, Any]:
    payload = await request.json()
    try:
        return estimate_training(
            payload.get("file_ids") or [],
            payload.get("scopes") or {},
            payload.get("config") or payload,
        )
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc


@router.post("/jobs")
async def create_job(request: Request) -> dict[str, Any]:
    payload = await request.json()
    writer_name = (payload.get("writer_name") or "").strip()
    file_ids = payload.get("file_ids") or []
    if not writer_name:
        raise HTTPException(400, "请填写作家/风格名称。")
    if not file_ids:
        raise HTTPException(400, "请选择至少一个训练语料文件。注意：待翻译文献不会自动进入训练语料库。")
    goal_type = payload.get("goal_type") or "translator"
    if goal_type not in {"translator", "original", "mixed"}:
        raise HTTPException(400, "训练目标必须是 translator、original 或 mixed。")

    scopes = payload.get("scopes") or {}
    with transaction() as conn:
        placeholders = ",".join("?" for _ in file_ids)
        rows = conn.execute(
            f"SELECT id, original_name, sha256, status, excluded FROM files WHERE kind='corpus' AND id IN ({placeholders})",
            tuple(file_ids),
        ).fetchall()
        found = {row["id"]: dict(row) for row in rows}
        missing = [file_id for file_id in file_ids if file_id not in found]
        if missing:
            raise HTTPException(400, f"部分训练语料不存在或不是 corpus 类型：{missing[:5]}")

    writer_key = _writer_key(writer_name, payload.get("writer_key") or "")
    is_lin = writer_key == "lin_shu" or writer_name == "林纾"
    flow_choice = payload.get("flow_choice") or ("two_stage" if goal_type != "original" else "direct")
    if goal_type == "translator":
        flow_type = "two_stage_required" if is_lin or payload.get("strict_two_stage") else "two_stage_available"
        explanation = "翻译家风格默认采用“外文→普通中文→译者风格”两阶段；林纾模式强制两阶段，不能用一次直接模仿调用替代。"
    elif goal_type == "original":
        flow_type = "two_stage_available" if flow_choice == "two_stage" else "direct_available"
        explanation = "原创写作风格可直接进行中文风格迁移；若源文献为外文，仍建议使用两阶段流程。"
    else:
        flow_type = "mixed_available"
        explanation = "综合人物风格的原创、译作、书信/日记等分库分标签管理；本次任务需明确主训文体，不默认混成一种风格。"

    config = {
        "goal_type": goal_type,
        "flow_choice": flow_choice,
        "flow_explanation": explanation,
        "split_ratios": payload.get("split_ratios") or {"train": 0.7, "val": 0.15, "test": 0.15},
        "pair_chunk_chars": int(payload.get("pair_chunk_chars") or 900),
        "rule_batch_size": int(payload.get("rule_batch_size") or 20),
        "top_k": int(payload.get("top_k") or 5),
        "rule_limit": int(payload.get("rule_limit") or 10),
        "rule_min_confidence": float(payload.get("rule_min_confidence") or 0.55),
        "validation_case_limit": int(payload.get("validation_case_limit") or 12),
        "final_case_limit": int(payload.get("final_case_limit") or 30),
        "max_pairs": int(payload.get("max_pairs") or 0),
        "max_exemplars": int(payload.get("max_exemplars") or 0),
        "max_rules": int(payload.get("max_rules") or 0),
        "offline_agent_generation": bool(payload.get("offline_agent_generation")),
        "work_metadata": payload.get("work_metadata") or {},
        "include_auxiliary": bool(payload.get("include_auxiliary")),
        "allow_local_normalizer": bool(payload.get("allow_local_normalizer")),
        "allow_local_only_training": bool(payload.get("allow_local_only_training")),
        "reference_file_ids": payload.get("reference_file_ids") or [],
        "other_pack_id": payload.get("other_pack_id") or "",
        "test_mode": bool(payload.get("test_mode")),
        "applicable_scope": payload.get("applicable_scope") or "",
        "notes": payload.get("notes") or "",
        "model_config_ids": payload.get("model_config_ids") or {},
    }
    job_id = new_id("train")
    now = utc_now()
    with transaction() as conn:
        conn.execute(
            """INSERT INTO training_jobs(id,name,writer_name,writer_key,goal_type,flow_type,status,stage,
               progress,config,scope,counts,created_at,updated_at)
               VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                job_id,
                payload.get("name") or f"{writer_name}语料训练",
                writer_name,
                writer_key,
                goal_type,
                flow_type,
                "draft",
                "created",
                0,
                json.dumps(config, ensure_ascii=False),
                json.dumps({"scopes": scopes}, ensure_ascii=False),
                json.dumps({"file_count": len(file_ids)}, ensure_ascii=False),
                now,
                now,
            ),
        )
        for file_id in file_ids:
            scope = scopes.get(file_id) or {}
            conn.execute(
                "INSERT INTO job_files(job_id,file_id,original_name,sha256,scope) VALUES(?,?,?,?,?)",
                (job_id, file_id, found[file_id]["original_name"], found[file_id]["sha256"], json.dumps(scope, ensure_ascii=False)),
            )
    store.init_steps(job_id)
    return get_job(job_id)


@router.get("/jobs")
def list_jobs() -> dict[str, Any]:
    with transaction() as conn:
        rows = [dict(r) for r in conn.execute(
            "SELECT * FROM training_jobs ORDER BY created_at DESC LIMIT 200"
        ).fetchall()]
    return {"jobs": [_parse(row) for row in rows]}


@router.get("/jobs/{job_id}")
def get_job(job_id: str) -> dict[str, Any]:
    job = store.get_job(job_id)
    if not job:
        raise HTTPException(404, "训练任务不存在")
    job = _parse(job)
    job["steps"] = store.get_steps(job_id)
    for step in job["steps"]:
        for field in ("stats", "artifacts"):
            try:
                step[field] = json.loads(step.get(field) or ("{}" if field != "artifacts" else "{}"))
            except json.JSONDecodeError:
                pass
    with transaction() as conn:
        pack = conn.execute(
            "SELECT id,pack_key,version,status,component_hash,created_at,published_at FROM packs WHERE id=?",
            (job.get("current_pack_id"),),
        ).fetchone()
        job["current_pack"] = dict(pack) if pack else None
        job["active_thread"] = jobs_manager.is_active(f"training-{job_id}") or jobs_manager.is_active(f"final-{job_id}")
    return job


@router.get("/jobs/{job_id}/logs")
def job_logs(job_id: str, limit: int = 200) -> dict[str, Any]:
    with transaction() as conn:
        rows = conn.execute(
            "SELECT id,level,message,created_at FROM job_logs WHERE job_type='training' AND job_id=? ORDER BY id DESC LIMIT ?",
            (job_id, limit),
        ).fetchall()
    return {"logs": [dict(r) for r in reversed(rows)]}


@router.get("/jobs/{job_id}/files")
def job_files(job_id: str) -> dict[str, Any]:
    with transaction() as conn:
        rows = conn.execute(
            """SELECT jf.*, f.detected_type, f.page_count, f.status AS file_status, f.metadata
               FROM job_files jf LEFT JOIN files f ON f.id=jf.file_id WHERE jf.job_id=? ORDER BY jf.rowid""",
            (job_id,),
        ).fetchall()
    result = []
    for row in rows:
        item = dict(row)
        item["scope"] = json.loads(item.get("scope") or "{}")
        item["metadata"] = json.loads(item.get("metadata") or "{}")
        result.append(item)
    return {"files": result}


@router.get("/jobs/{job_id}/units")
def job_units(job_id: str, split: str = "") -> dict[str, Any]:
    sql = "SELECT * FROM dataset_units WHERE job_id=?"
    params: list[Any] = [job_id]
    if split:
        sql += " AND split=?"
        params.append(split)
    sql += " ORDER BY split, page_start"
    with transaction() as conn:
        rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    for row in rows:
        row["segment_ids"] = json.loads(row.get("segment_ids") or "[]")
    return {"units": rows}


@router.get("/jobs/{job_id}/segments")
def job_segments(job_id: str, split: str = "", limit: int = 200) -> dict[str, Any]:
    sql = "SELECT id,segment_id,work_title,chapter,page_start,page_end,content_class,scene_tags,include,split,exclude_reason,substr(clean_text,1,500) AS excerpt,fingerprint FROM job_segments WHERE job_id=?"
    params: list[Any] = [job_id]
    if split:
        sql += " AND split=?"
        params.append(split)
    sql += " ORDER BY page_start, para_index LIMIT ?"
    params.append(min(2000, limit))
    with transaction() as conn:
        rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    for row in rows:
        row["scene_tags"] = json.loads(row.get("scene_tags") or "[]")
        row["page_start_1based"] = int(row.get("page_start") or 0) + 1
    return {"segments": rows}


@router.get("/jobs/{job_id}/pairs")
def job_pairs(job_id: str, qc_status: str = "", limit: int = 100) -> dict[str, Any]:
    sql = "SELECT * FROM pairs WHERE job_id=?"
    params: list[Any] = [job_id]
    if qc_status:
        sql += " AND qc_status=?"
        params.append(qc_status)
    sql += " ORDER BY created_at LIMIT ?"
    params.append(min(1000, limit))
    with transaction() as conn:
        rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    for row in rows:
        for field in ("scene_tags", "qc_issues", "metadata"):
            row[field] = json.loads(row.get(field) or ("[]" if field != "metadata" else "{}"))
    return {"pairs": rows}


@router.get("/jobs/{job_id}/rules")
def job_rules(job_id: str, status_filter: str = "") -> dict[str, Any]:
    sql = "SELECT * FROM rules WHERE job_id=? AND COALESCE(pack_id,'')=''"
    params: list[Any] = [job_id]
    if status_filter:
        sql += " AND status=?"
        params.append(status_filter)
    sql += " ORDER BY CASE status WHEN 'verified' THEN 1 WHEN 'candidate' THEN 2 WHEN 'hypothesis' THEN 4 ELSE 3 END, confidence DESC"
    with transaction() as conn:
        rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    for row in rows:
        row["evidence"] = json.loads(row.get("evidence") or "{}")
        row["counter_examples"] = json.loads(row.get("counter_examples") or "[]")
    return {"rules": rows}


@router.get("/jobs/{job_id}/exemplars")
def job_exemplars(job_id: str, limit: int = 100) -> dict[str, Any]:
    with transaction() as conn:
        rows = [dict(r) for r in conn.execute(
            "SELECT id,work_title,chapter,page_start,page_end,scene_tags,substr(modern_text,1,500) AS modern_excerpt,substr(target_text,1,700) AS target_excerpt FROM exemplars WHERE job_id=? AND COALESCE(pack_id,'')='' LIMIT ?",
            (job_id, min(1000, limit)),
        ).fetchall()]
    for row in rows:
        row["scene_tags"] = json.loads(row.get("scene_tags") or "[]")
        row["page_start_1based"] = int(row.get("page_start") or 0) + 1
    return {"exemplars": rows}


@router.get("/jobs/{job_id}/artifacts")
def job_artifacts(job_id: str) -> dict[str, Any]:
    with transaction() as conn:
        rows = [dict(r) for r in conn.execute(
            "SELECT id,step_key,kind,label,path,created_at FROM artifacts WHERE job_type='training' AND job_id=? ORDER BY created_at",
            (job_id,),
        ).fetchall()]
    return {"artifacts": rows}


@router.get("/artifacts/{artifact_id}/content")
def artifact_content(artifact_id: str) -> Any:
    with transaction() as conn:
        row = conn.execute("SELECT * FROM artifacts WHERE id=?", (artifact_id,)).fetchone()
    if not row:
        raise HTTPException(404, "产物不存在")
    path = Path(row["path"]).resolve()
    if JOB_DIR.resolve() not in path.parents and not str(path).startswith(str(JOB_DIR.resolve())):
        raise HTTPException(403, "非法路径")
    if not path.exists():
        raise HTTPException(404, "产物文件已被移动或删除")
    text = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix.lower() == ".json":
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            pass
    return {"path": str(path), "content": text[:200000], "truncated": len(text) > 200000}


@router.get("/artifacts/{artifact_id}/download")
def artifact_download(artifact_id: str) -> FileResponse:
    with transaction() as conn:
        row = conn.execute("SELECT * FROM artifacts WHERE id=?", (artifact_id,)).fetchone()
    if not row:
        raise HTTPException(404, "产物不存在")
    path = Path(row["path"])
    if not path.exists() or JOB_DIR.resolve() not in path.resolve().parents:
        raise HTTPException(404, "文件不可下载")
    return FileResponse(path, filename=path.name)


@router.post("/jobs/{job_id}/start")
def start_job(job_id: str) -> dict[str, Any]:
    if not store.get_job(job_id):
        raise HTTPException(404, "训练任务不存在")
    started = jobs_manager.start_training(job_id)
    return {"started": started, "active": jobs_manager.is_active(f"training-{job_id}")}


@router.post("/jobs/{job_id}/cancel")
def cancel_job(job_id: str) -> dict[str, Any]:
    if not store.get_job(job_id):
        raise HTTPException(404, "训练任务不存在")
    store.update_job(job_id, status="cancelling", error="用户请求取消；已完成步骤和产物会保留。")
    return {"ok": True}


@router.post("/jobs/{job_id}/calibrate")
async def calibrate(job_id: str, request: Request) -> dict[str, Any]:
    payload = await request.json()
    try:
        result = runner.reset_for_calibration(
            job_id,
            feedback=payload.get("feedback") or {},
            acknowledge_test_reuse=bool(payload.get("acknowledge_test_reuse")),
        )
    except RuntimeError as exc:
        raise HTTPException(409, str(exc)) from exc
    if payload.get("start", True):
        jobs_manager.start_training(job_id)
        result["started"] = True
    return result


@router.post("/jobs/{job_id}/freeze-final")
async def freeze_final(job_id: str, request: Request) -> dict[str, Any]:
    payload = await request.json()
    job = store.get_job(job_id)
    if not job:
        raise HTTPException(404, "训练任务不存在")
    existing_report = store.load_job_json_artifact(job_id, "final_test", "final-test-report.json", None)
    if existing_report:
        raise HTTPException(409, "该候选版本已运行过最终测试；系统阻止重复刷分。若修改规则，请创建新版本并准备独立测试集。")
    if job.get("test_locked") and job.get("status") != "awaiting_confirmation":
        raise HTTPException(409, "最终测试已锁定或任务正在运行。")
    if jobs_manager.is_active(f"final-{job_id}"):
        return {"started": False, "message": "最终测试正在运行。"}
    started = jobs_manager.start_final_test(job_id, payload.get("case_limit"))
    return {"started": started, "message": "候选包已冻结，最终测试在后台仅运行一次。" if started else "已有任务运行中。"}


@router.post("/jobs/{job_id}/publish")
async def publish(job_id: str, request: Request) -> dict[str, Any]:
    payload = await request.json()
    if not payload.get("confirm"):
        raise HTTPException(400, "发布必须由用户显式确认（confirm=true）。")
    try:
        pack = runner.publish_release(job_id, version=(payload.get("version") or "").strip(), confirm=True)
    except RuntimeError as exc:
        raise HTTPException(409, str(exc)) from exc
    except Exception as exc:
        raise HTTPException(400, str(exc)) from exc
    return pack


@router.patch("/rules/{rule_id}")
async def edit_rule(rule_id: str, request: Request) -> dict[str, Any]:
    payload = await request.json()
    with transaction() as conn:
        row = conn.execute("SELECT * FROM rules WHERE id=?", (rule_id,)).fetchone()
        if not row:
            raise HTTPException(404, "规则不存在")
        if row["pack_id"]:
            raise HTTPException(409, "已进入不可变风格包的规则不能直接改写；请在训练任务规则上校准并生成新的包版本。")
        fields = {}
        for key in ("name", "trigger_scene", "input_features", "action", "exclusions", "status", "confidence"):
            if key in payload:
                fields[key] = payload[key]
        if "confidence" in fields:
            try:
                fields["confidence"] = float(fields["confidence"])
            except (TypeError, ValueError):
                raise HTTPException(400, "confidence 必须是 0-1 数字")
        if not fields:
            return dict(row)
        assignments = ", ".join(f"{key}=?" for key in fields) + ", updated_at=?"
        params = list(fields.values()) + [utc_now(), rule_id]
        conn.execute(f"UPDATE rules SET {assignments} WHERE id=?", params)
        updated = conn.execute("SELECT * FROM rules WHERE id=?", (rule_id,)).fetchone()
    result = dict(updated)
    result["evidence"] = json.loads(result.get("evidence") or "{}")
    return result
