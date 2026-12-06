from __future__ import annotations

import json
import random

from fastapi import APIRouter, HTTPException, Request

from ..db import transaction
from ..util import new_id, utc_now


router = APIRouter(prefix="/api", tags=["evaluation"])

DEFAULT_DIMENSIONS = [
    {"key": "style", "label": "文体辨识度", "scale": "1-5"},
    {"key": "fidelity", "label": "人物/事件/因果保真", "scale": "1-5"},
    {"key": "scene_fit", "label": "场景适配", "scale": "1-5"},
    {"key": "consistency", "label": "称谓与长文一致性", "scale": "1-5"},
    {"key": "avoid_mechanical", "label": "避免机械古雅/翻译腔", "scale": "1-5"},
    {"key": "overall", "label": "综合文学质量", "scale": "1-5"},
]


def _load_run(run_id: str) -> dict:
    with transaction() as conn:
        run = conn.execute("SELECT * FROM evaluation_runs WHERE id=?", (run_id,)).fetchone()
        if not run:
            raise HTTPException(404, "评估任务不存在")
        result = dict(run)
        for field in ("config", "summary", "model_roles"):
            try:
                result[field] = json.loads(result.get(field) or "{}")
            except json.JSONDecodeError:
                pass
        cases = [dict(r) for r in conn.execute(
            "SELECT * FROM evaluation_cases WHERE run_id=? ORDER BY case_index", (run_id,)
        ).fetchall()]
        for case in cases:
            try:
                case["source_locator"] = json.loads(case.get("source_locator") or "{}")
                case["metrics"] = json.loads(case.get("metrics") or "{}")
            except json.JSONDecodeError:
                pass
            outputs = [dict(o) for o in conn.execute(
                "SELECT * FROM evaluation_outputs WHERE case_id=? ORDER BY arm", (case["id"],)
            ).fetchall()]
            for output in outputs:
                for field in ("retrieved_rule_ids", "retrieved_exemplar_ids", "metrics"):
                    try:
                        output[field] = json.loads(output.get(field) or ("[]" if "ids" in field else "{}"))
                    except json.JSONDecodeError:
                        output[field] = [] if "ids" in field else {}
            case["outputs"] = outputs
        result["cases"] = cases
    return result


@router.get("/evaluations")
def list_evaluations(job_id: str = "", pack_id: str = "") -> dict:
    sql = "SELECT id,job_id,translation_job_id,pack_id,kind,status,split,summary,created_at,finished_at,test_set_reused FROM evaluation_runs WHERE 1=1"
    params: list = []
    if job_id:
        sql += " AND job_id=?"
        params.append(job_id)
    if pack_id:
        sql += " AND pack_id=?"
        params.append(pack_id)
    sql += " ORDER BY created_at DESC LIMIT 100"
    with transaction() as conn:
        rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    for row in rows:
        try:
            row["summary"] = json.loads(row.get("summary") or "{}")
        except json.JSONDecodeError:
            row["summary"] = {}
    return {"runs": rows}


@router.get("/evaluations/{run_id}")
def evaluation_detail(run_id: str) -> dict:
    return _load_run(run_id)


@router.post("/evaluations/{run_id}/blind-sessions")
async def create_blind_session(run_id: str, request: Request) -> dict:
    payload = await request.json()
    run = _load_run(run_id)
    if not run.get("cases"):
        raise HTTPException(400, "该评估没有可盲评的案例。")
    session_id = new_id("blind")
    mapping = {"cases": {}, "run_id": run_id}
    rng = random.Random(f"{run_id}-{utc_now()}")
    with transaction() as conn:
        for case in run["cases"]:
            arms = [output["arm"] for output in case.get("outputs", []) if output.get("text")]
            rng.shuffle(arms)
            labels = [chr(65 + i) for i in range(len(arms))]
            mapping["cases"][case["id"]] = {label: arm for label, arm in zip(labels, arms)}
        dimensions = payload.get("dimensions") or DEFAULT_DIMENSIONS
        conn.execute(
            """INSERT INTO blind_sessions(id,evaluation_run_id,title,status,mapping,dimensions,created_at)
               VALUES(?,?,?,?,?,?,?)""",
            (
                session_id,
                run_id,
                payload.get("title") or f"盲评：{run.get('kind')} / {run.get('split')}",
                "open",
                json.dumps(mapping, ensure_ascii=False),
                json.dumps(dimensions, ensure_ascii=False),
                utc_now(),
            ),
        )
    return get_blind_session(session_id)


def _session_row(session_id: str) -> dict:
    with transaction() as conn:
        row = conn.execute("SELECT * FROM blind_sessions WHERE id=?", (session_id,)).fetchone()
        if not row:
            raise HTTPException(404, "盲评会话不存在")
        session = dict(row)
        session["dimensions"] = json.loads(session.get("dimensions") or "[]")
        mapping = json.loads(session.get("mapping") or "{}")
        reviews = [dict(r) for r in conn.execute(
            "SELECT id,case_id,reviewer_name,scores,comment,created_at FROM blind_reviews WHERE session_id=? ORDER BY created_at",
            (session_id,),
        ).fetchall()]
        for review in reviews:
            review["scores"] = json.loads(review.get("scores") or "{}")
        return session, mapping, reviews


def _blind_payload(session_id: str, *, reveal: bool = False) -> dict:
    session, mapping, reviews = _session_row(session_id)
    run = _load_run(session["evaluation_run_id"])
    cases = []
    case_map = {case["id"]: case for case in run.get("cases", [])}
    with transaction() as conn:
        output_rows = {}
        for case_id in case_map:
            output_rows[case_id] = [dict(o) for o in conn.execute(
                "SELECT id,case_id,arm,text,model_name,pack_id,metrics FROM evaluation_outputs WHERE case_id=? ORDER BY arm",
                (case_id,),
            ).fetchall()]

    for case_id, label_map in (mapping.get("cases") or {}).items():
        case = case_map.get(case_id)
        if not case:
            continue
        by_arm = {output["arm"]: output for output in output_rows.get(case_id, [])}
        outputs = []
        for label in sorted(label_map):
            arm = label_map[label]
            output = by_arm.get(arm)
            if not output or not output.get("text"):
                continue
            item = {"label": label, "text": output["text"]}
            if reveal or session["status"] == "revealed":
                metrics = output.get("metrics")
                if isinstance(metrics, str):
                    try:
                        metrics = json.loads(metrics or "{}")
                    except json.JSONDecodeError:
                        metrics = {}
                item.update({
                    "arm": arm,
                    "output_id": output["id"],
                    "model_name": output.get("model_name"),
                    "pack_id": output.get("pack_id"),
                    "metrics": metrics,
                })
            outputs.append(item)
        case_payload = {
            "case_id": case_id,
            "case_index": case.get("case_index"),
            "input_text": case.get("input_text"),
            "outputs": outputs,
        }
        if reveal or session["status"] == "revealed":
            case_payload["reference_text"] = case.get("reference_text")
            case_payload["source_locator"] = case.get("source_locator")
            case_payload["mapping"] = label_map
        cases.append(case_payload)

    payload = {
        "id": session["id"],
        "title": session["title"],
        "status": session["status"],
        "dimensions": session["dimensions"],
        "evaluation_run_id": session["evaluation_run_id"],
        "cases": cases,
        "reviews": reviews if reveal or session["status"] == "revealed" else [],
        "review_count": len(reviews),
        "blind_notice": "评审期间仅显示随机标签 A/B/C，不显示作家包、模型或基线名称。" if session["status"] != "revealed" else "已揭盲：可查看系统标签、参考译文和指标。",
    }
    return payload


@router.get("/blind-sessions")
def list_sessions() -> dict:
    with transaction() as conn:
        rows = [dict(r) for r in conn.execute(
            "SELECT id,evaluation_run_id,title,status,created_at,revealed_at FROM blind_sessions ORDER BY created_at DESC LIMIT 100"
        ).fetchall()]
        counts = {row["id"]: conn.execute("SELECT COUNT(*) AS c FROM blind_reviews WHERE session_id=?", (row["id"],)).fetchone()["c"] for row in rows}
    for row in rows:
        row["review_count"] = counts.get(row["id"], 0)
    return {"sessions": rows}


@router.get("/blind-sessions/{session_id}")
def get_blind_session(session_id: str) -> dict:
    return _blind_payload(session_id)


@router.post("/blind-sessions/{session_id}/reviews")
async def submit_review(session_id: str, request: Request) -> dict:
    payload = await request.json()
    session, mapping, _ = _session_row(session_id)
    if session["status"] != "open":
        raise HTTPException(409, "会话已揭盲或关闭，不能再提交盲评。")
    case_id = payload.get("case_id")
    if not case_id or case_id not in (mapping.get("cases") or {}):
        raise HTTPException(400, "case_id 不属于该盲评会话。")
    review_id = new_id("review")
    with transaction() as conn:
        conn.execute(
            """INSERT INTO blind_reviews(id,session_id,case_id,reviewer_name,scores,comment,created_at)
               VALUES(?,?,?,?,?,?,?)""",
            (
                review_id,
                session_id,
                case_id,
                payload.get("reviewer_name") or "匿名评审",
                json.dumps(payload.get("scores") or {}, ensure_ascii=False),
                payload.get("comment") or "",
                utc_now(),
            ),
        )
    return {"ok": True, "review_id": review_id}


@router.post("/blind-sessions/{session_id}/reveal")
def reveal_session(session_id: str) -> dict:
    session, _, _ = _session_row(session_id)
    with transaction() as conn:
        conn.execute(
            "UPDATE blind_sessions SET status='revealed', revealed_at=? WHERE id=?",
            (utc_now(), session_id),
        )
    return _blind_payload(session_id, reveal=True)
