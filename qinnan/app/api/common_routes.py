from __future__ import annotations

import json
from pathlib import Path

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from ..config import APP_VERSION, ENABLE_TEST_PROVIDER
from ..db import transaction
from ..parsers.ocr import ocr_status
from ..security import decrypt_secret
from ..util import redact_secrets


router = APIRouter(prefix="/api", tags=["common"])


@router.get("/health")
def health() -> dict:
    ocr = ocr_status()
    with transaction() as conn:
        counts = {
            "source_files": conn.execute("SELECT COUNT(*) AS c FROM files WHERE kind='source'").fetchone()["c"],
            "corpus_files": conn.execute("SELECT COUNT(*) AS c FROM files WHERE kind='corpus'").fetchone()["c"],
            "training_jobs": conn.execute("SELECT COUNT(*) AS c FROM training_jobs").fetchone()["c"],
            "translation_jobs": conn.execute("SELECT COUNT(*) AS c FROM translation_jobs").fetchone()["c"],
            "published_packs": conn.execute("SELECT COUNT(*) AS c FROM packs WHERE status='published'").fetchone()["c"],
            "total_packs": conn.execute("SELECT COUNT(*) AS c FROM packs").fetchone()["c"],
        }
        configured_roles = conn.execute(
            "SELECT role, COUNT(*) AS c FROM model_configs WHERE enabled=1 AND COALESCE(api_key_encrypted,'')!='' AND base_url!='' AND model!='' GROUP BY role"
        ).fetchall()
    return {
        "ok": True,
        "version": APP_VERSION,
        "counts": counts,
        "configured_roles": {row["role"]: row["c"] for row in configured_roles},
        "ocr": {"available": ocr.available, "backend": ocr.backend, "message": ocr.message},
        "test_provider_enabled": ENABLE_TEST_PROVIDER,
        "principle": "系统不预置、不隐藏、不静默调用任何默认生成模型；所有生成步骤使用用户配置的 API。",
    }


@router.get("/history")
def history(limit: int = 50) -> dict:
    limit = min(200, limit)
    with transaction() as conn:
        training = [dict(r) for r in conn.execute(
            "SELECT id,name,writer_name,status,stage,progress,current_pack_version,created_at,updated_at,'training' AS job_type FROM training_jobs ORDER BY updated_at DESC LIMIT ?",
            (limit,),
        ).fetchall()]
        translations = [dict(r) for r in conn.execute(
            "SELECT id,name,writer_name,status,stage,progress,pack_version,created_at,updated_at,'translation' AS job_type FROM translation_jobs ORDER BY updated_at DESC LIMIT ?",
            (limit,),
        ).fetchall()]
        exports = [dict(r) for r in conn.execute(
            "SELECT id,job_type,job_id,format,path,created_at FROM exports ORDER BY created_at DESC LIMIT ?",
            (limit,),
        ).fetchall()]
    jobs = training + translations
    jobs.sort(key=lambda item: item.get("updated_at") or item.get("created_at") or "", reverse=True)
    return {"jobs": jobs[:limit], "exports": exports}


def _known_keys() -> list[str]:
    keys = []
    with transaction() as conn:
        for row in conn.execute("SELECT api_key_encrypted FROM model_configs").fetchall():
            value = decrypt_secret(row["api_key_encrypted"])
            if value:
                keys.append(value)
    return keys


@router.get("/model-calls")
def list_calls(job_id: str = "", job_type: str = "", purpose: str = "", limit: int = 100) -> dict:
    sql = """SELECT rowid AS seq,id,created_at,purpose,job_type,job_id,ref_id,stage,provider_name,protocol,base_url,model,
                    pack_id,pack_version,status,prompt_tokens,completion_tokens,total_tokens,latency_ms,error
             FROM model_calls WHERE 1=1"""
    params: list = []
    if job_id:
        sql += " AND job_id=?"
        params.append(job_id)
    if job_type:
        sql += " AND job_type=?"
        params.append(job_type)
    if purpose:
        sql += " AND purpose=?"
        params.append(purpose)
    sql += " ORDER BY rowid DESC LIMIT ?"
    params.append(min(500, limit))
    known_keys = _known_keys()
    with transaction() as conn:
        rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    for row in rows:
        row["error"] = redact_secrets(row.get("error") or "", known_keys)
        row["base_url"] = redact_secrets(row.get("base_url") or "", known_keys)
    return {"calls": rows}


@router.get("/model-calls/{call_id}")
def call_detail(call_id: str) -> dict:
    with transaction() as conn:
        row = conn.execute("SELECT * FROM model_calls WHERE id=?", (call_id,)).fetchone()
    if not row:
        raise HTTPException(404, "调用记录不存在")
    result = dict(row)
    known_keys = _known_keys()
    for field in ("request_json", "response_text", "error", "base_url"):
        result[field] = redact_secrets(result.get(field) or "", known_keys)
    try:
        result["request"] = json.loads(result.pop("request_json") or "{}")
    except json.JSONDecodeError:
        result["request"] = {"raw": result.pop("request_json", "")}
    return result


@router.get("/exports/{export_id}/download")
def download_export_common(export_id: str) -> FileResponse:
    with transaction() as conn:
        row = conn.execute("SELECT * FROM exports WHERE id=?", (export_id,)).fetchone()
    if not row:
        raise HTTPException(404, "导出记录不存在")
    path = Path(row["path"])
    if not path.exists():
        raise HTTPException(404, "导出文件已被移动或删除")
    return FileResponse(path, filename=path.name)
