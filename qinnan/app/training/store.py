from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from ..config import JOB_DIR
from ..db import transaction
from ..util import json_dumps, new_id, utc_now, write_json, write_text


STEP_DEFS = [
    ("snapshot_clean", 1, "语料快照、清洗与来源标注"),
    ("split_leakage", 2, "训练/验证/最终测试隔离与泄漏检查"),
    ("statistics", 3, "可量化文体统计"),
    ("pseudo_pairs", 4, "普通中文伪平行样本构造"),
    ("rule_extraction", 5, "候选风格规则提取"),
    ("rule_verification", 6, "规则原文回查、冲突与置信度管理"),
    ("exemplar_index", 7, "分类样例库与检索索引构建"),
    ("pack_generation", 8, "风格包生成"),
    ("validation_calibration", 9, "验证集基线对照与校准"),
    ("final_test", 10, "最终测试集封存评估"),
]


def job_dir(job_id: str) -> Path:
    path = JOB_DIR / job_id
    path.mkdir(parents=True, exist_ok=True)
    return path


def step_dir(job_id: str, step_key: str) -> Path:
    order = dict((key, order) for key, order, _ in STEP_DEFS).get(step_key, 99)
    path = job_dir(job_id) / f"{order:02d}_{step_key}"
    path.mkdir(parents=True, exist_ok=True)
    return path


def get_job(job_id: str) -> dict[str, Any] | None:
    with transaction() as conn:
        row = conn.execute("SELECT * FROM training_jobs WHERE id=?", (job_id,)).fetchone()
        return dict(row) if row else None


def update_job(job_id: str, **fields: Any) -> None:
    if not fields:
        return
    fields["updated_at"] = utc_now()
    assignments = ", ".join(f"{key}=?" for key in fields)
    params = list(fields.values()) + [job_id]
    with transaction() as conn:
        conn.execute(f"UPDATE training_jobs SET {assignments} WHERE id=?", params)


def update_counts(job_id: str, **counts: Any) -> None:
    job = get_job(job_id)
    current = json.loads((job or {}).get("counts") or "{}")
    current.update(counts)
    update_job(job_id, counts=json_dumps(current))


def init_steps(job_id: str) -> None:
    now = utc_now()
    with transaction() as conn:
        for key, order, label in STEP_DEFS:
            conn.execute(
                """INSERT OR IGNORE INTO job_steps(job_id,step_key,step_order,label,status,created_at)
                   VALUES(?,?,?,?,?,?)""",
                (job_id, key, order, label, "pending", now),
            )


def get_steps(job_id: str) -> list[dict[str, Any]]:
    with transaction() as conn:
        rows = conn.execute(
            "SELECT * FROM job_steps WHERE job_id=? ORDER BY step_order", (job_id,)
        ).fetchall()
        return [dict(row) for row in rows]


def update_step(
    job_id: str,
    step_key: str,
    *,
    status: str | None = None,
    progress: float | None = None,
    stats: dict[str, Any] | None = None,
    artifacts: dict[str, Any] | None = None,
    error: str | None = None,
    increment_attempt: bool = False,
) -> None:
    sets = []
    params: list[Any] = []
    if status is not None:
        sets.append("status=?")
        params.append(status)
        if status == "running":
            sets.append("started_at=COALESCE(NULLIF(started_at,''), ?)")
            params.append(utc_now())
        if status in {"completed", "failed", "waiting"}:
            sets.append("finished_at=?")
            params.append(utc_now())
    if progress is not None:
        sets.append("progress=?")
        params.append(float(progress))
    if stats is not None:
        sets.append("stats=?")
        params.append(json_dumps(stats))
    if artifacts is not None:
        sets.append("artifacts=?")
        params.append(json_dumps(artifacts))
    if error is not None:
        sets.append("error=?")
        params.append(error[:4000])
    if increment_attempt:
        sets.append("attempts=attempts+1")
    if not sets:
        return
    params.append(job_id)
    params.append(step_key)
    with transaction() as conn:
        conn.execute(f"UPDATE job_steps SET {', '.join(sets)} WHERE job_id=? AND step_key=?", params)


def step_artifacts(job_id: str, step_key: str) -> dict[str, Any]:
    steps = {step["step_key"]: step for step in get_steps(job_id)}
    return json.loads((steps.get(step_key) or {}).get("artifacts") or "{}")


def save_json_artifact(job_id: str, step_key: str, filename: str, data: Any) -> str:
    path = step_dir(job_id, step_key) / filename
    write_json(path, data)
    artifacts = step_artifacts(job_id, step_key)
    artifacts[filename] = str(path)
    update_step(job_id, step_key, artifacts=artifacts)
    with transaction() as conn:
        conn.execute(
            """INSERT INTO artifacts(id,job_type,job_id,step_key,kind,label,path,metadata,created_at)
               VALUES(?,?,?,?,?,?,?,?,?)""",
            (
                new_id("art"),
                "training",
                job_id,
                step_key,
                filename.rsplit(".", 1)[-1],
                filename,
                str(path),
                json_dumps({}),
                utc_now(),
            ),
        )
    return str(path)


def save_text_artifact(job_id: str, step_key: str, filename: str, text: str) -> str:
    path = step_dir(job_id, step_key) / filename
    write_text(path, text)
    artifacts = step_artifacts(job_id, step_key)
    artifacts[filename] = str(path)
    update_step(job_id, step_key, artifacts=artifacts)
    return str(path)


def load_job_json_artifact(job_id: str, step_key: str, filename: str, default: Any = None) -> Any:
    path = step_dir(job_id, step_key) / filename
    if not path.exists():
        return default
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def log(job_id: str, message: str, level: str = "info") -> None:
    from ..db import log_job

    log_job("training", job_id, message, level)


def rows_to_dicts(rows: list[Any]) -> list[dict[str, Any]]:
    return [dict(row) for row in rows]
