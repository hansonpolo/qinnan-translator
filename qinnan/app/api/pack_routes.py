from __future__ import annotations

import json
import zipfile
from pathlib import Path
from urllib.parse import unquote

from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import FileResponse

from ..config import EXPORT_DIR, PACK_DIR
from ..db import transaction
from ..training.packager import import_pack
from ..translation.reference_layers import reference_files_for_export
from ..translation.runtime import clear_cache
from ..util import new_id, safe_filename, utc_now


router = APIRouter(prefix="/api/packs", tags=["packs"])


def _serialize(row: dict) -> dict:
    row = dict(row)
    try:
        row["manifest"] = json.loads(row.get("manifest") or "{}")
    except json.JSONDecodeError:
        row["manifest"] = {}
    try:
        row["generation_mode"] = json.loads(row.get("generation_mode") or "{}")
    except json.JSONDecodeError:
        row["generation_mode"] = {}
    return row


@router.get("")
def list_packs(writer_key: str = "", status_filter: str = "") -> dict:
    sql = "SELECT * FROM packs WHERE 1=1"
    params: list = []
    if writer_key:
        sql += " AND writer_key=?"
        params.append(writer_key)
    if status_filter:
        sql += " AND status=?"
        params.append(status_filter)
    sql += " ORDER BY created_at DESC LIMIT 300"
    with transaction() as conn:
        rows = [_serialize(dict(r)) for r in conn.execute(sql, params).fetchall()]
        for pack in rows:
            pack["rule_count"] = conn.execute("SELECT COUNT(*) AS c FROM rules WHERE pack_id=?", (pack["id"],)).fetchone()["c"]
            pack["exemplar_count"] = conn.execute("SELECT COUNT(*) AS c FROM exemplars WHERE pack_id=?", (pack["id"],)).fetchone()["c"]
    return {"packs": rows}


@router.get("/{pack_id}")
def pack_detail(pack_id: str) -> dict:
    with transaction() as conn:
        row = conn.execute("SELECT * FROM packs WHERE id=?", (pack_id,)).fetchone()
        if not row:
            raise HTTPException(404, "风格包不存在")
        pack = _serialize(dict(row))
        pack["rule_count"] = conn.execute("SELECT COUNT(*) AS c FROM rules WHERE pack_id=?", (pack_id,)).fetchone()["c"]
        pack["exemplar_count"] = conn.execute("SELECT COUNT(*) AS c FROM exemplars WHERE pack_id=?", (pack_id,)).fetchone()["c"]
        rules = [dict(r) for r in conn.execute(
            "SELECT rule_code,name,trigger_scene,source_work,source_chapter,source_page,confidence,status,evidence_level,support_count FROM rules WHERE pack_id=? ORDER BY confidence DESC",
            (pack_id,),
        ).fetchall()]
        pack["rules_summary"] = rules
        job = None
        evaluation_runs = []
        job_id = row["job_id"] or ""
        if job_id and not str(job_id).startswith("import"):
            job_row = conn.execute(
                "SELECT id,name,writer_name,writer_key,status,stage,progress,test_locked,current_pack_id,current_pack_version,error,updated_at FROM training_jobs WHERE id=?",
                (job_id,),
            ).fetchone()
            if job_row:
                job = dict(job_row)
            for run in conn.execute(
                "SELECT id,kind,status,split,pack_id,created_at,finished_at,summary,report_path FROM evaluation_runs WHERE job_id=? ORDER BY created_at DESC",
                (job_id,),
            ).fetchall():
                item = dict(run)
                try:
                    summary = json.loads(item.pop("summary", "") or "{}")
                except json.JSONDecodeError:
                    summary = {}
                item["case_count"] = summary.get("case_count")
                item["failure_case_count"] = summary.get("failure_case_count")
                item["mean_automated_score"] = (
                    (summary.get("arm_stats") or {}).get("pack", {}).get("mean_automated_score")
                )
                item["has_isolation"] = bool(summary.get("isolation"))
                item["summary_keys"] = list(summary.keys())
                evaluation_runs.append(item)
        pack["job"] = job
        pack["evaluation_runs"] = evaluation_runs
        root = Path(row["root_path"])
        report_files = []
        if root.exists():
            for path in sorted(root.rglob("*")):
                if not path.is_file():
                    continue
                rel = path.relative_to(root).as_posix()
                if rel == "manifest.json" or rel.startswith(("rules", "exemplars", "retrieval", "style-profile", "style-statistics", "transformation-playbook", "corpus-report", "anti-patterns", "lineage", "runtime-config", "prompts/")):
                    if rel.endswith((".md", ".json")) and (rel.startswith("evaluation/") or rel in {"corpus-report.md", "anti-patterns.md", "README.md", "GENERATION_DISCLOSURE.md"}):
                        report_files.append({"path": rel, "size": path.stat().st_size})
                elif rel.startswith("evaluation/") and rel.endswith((".md", ".json")):
                    report_files.append({"path": rel, "size": path.stat().st_size})
        pack["report_files"] = report_files[:100]
    return pack


@router.get("/{pack_id}/file-content")
def pack_file_content(pack_id: str, path: str = Query(..., min_length=1)) -> dict:
    with transaction() as conn:
        row = conn.execute("SELECT root_path FROM packs WHERE id=?", (pack_id,)).fetchone()
    if not row:
        raise HTTPException(404, "风格包不存在")
    root = Path(row["root_path"]).resolve()
    candidate = (root / path).resolve()
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise HTTPException(400, "非法路径") from exc
    if not candidate.is_file():
        raise HTTPException(404, "报告文件不存在")
    if candidate.suffix.lower() not in {".md", ".json", ".txt", ".jsonl", ".csv"}:
        raise HTTPException(400, "仅允许读取文本报告文件")
    if candidate.stat().st_size > 4_000_000:
        raise HTTPException(413, "报告文件过大，请下载后查看")
    content = candidate.read_text(encoding="utf-8", errors="replace")
    return {"path": path, "content": content, "size": candidate.stat().st_size}


@router.get("/{pack_id}/rules")
def pack_rules(pack_id: str) -> dict:
    with transaction() as conn:
        rows = [dict(r) for r in conn.execute(
            "SELECT * FROM rules WHERE pack_id=? ORDER BY status, confidence DESC", (pack_id,)
        ).fetchall()]
    for row in rows:
        row["evidence"] = json.loads(row.get("evidence") or "{}")
        row["counter_examples"] = json.loads(row.get("counter_examples") or "[]")
    return {"rules": rows}


@router.get("/{pack_id}/exemplars")
def pack_exemplars(pack_id: str, limit: int = 100) -> dict:
    with transaction() as conn:
        rows = [dict(r) for r in conn.execute(
            "SELECT id,work_title,chapter,page_start,page_end,scene_tags,modern_text,target_text FROM exemplars WHERE pack_id=? LIMIT ?",
            (pack_id, min(500, limit)),
        ).fetchall()]
    for row in rows:
        row["scene_tags"] = json.loads(row.get("scene_tags") or "[]")
    return {"exemplars": rows}


@router.get("/{pack_id}/export")
def export_pack(pack_id: str) -> FileResponse:
    with transaction() as conn:
        row = conn.execute("SELECT * FROM packs WHERE id=?", (pack_id,)).fetchone()
    if not row:
        raise HTTPException(404, "风格包不存在")
    root = Path(row["root_path"])
    if not root.exists() and (PACK_DIR / pack_id).exists():
        root = PACK_DIR / pack_id
    if not root.exists():
        raise HTTPException(404, "风格包目录缺失")
    manifest = json.loads(row["manifest"] or "{}")
    prefix = safe_filename(f"{row['pack_key']}-{row['version']}")
    zip_path = EXPORT_DIR / f"{prefix}-{pack_id[:8]}.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as archive:
        packaged = set()
        for path in root.rglob("*"):
            if path.is_file():
                rel = path.relative_to(root).as_posix()
                packaged.add(rel)
                archive.write(path, arcname=f"{prefix}/{rel}")
        # Legacy Lin Shu packs stay untouched on disk, but their new exports
        # include the mandatory additive reference layer for portability.
        for rel, source in reference_files_for_export(row["writer_key"], root):
            if rel not in packaged:
                archive.write(source, arcname=f"{prefix}/{rel}")
    with transaction() as conn:
        conn.execute(
            "INSERT INTO exports(id,job_type,job_id,format,options,path,created_at) VALUES(?,?,?,?,?,?,?)",
            (new_id("exp"), "pack", pack_id, "zip", json.dumps({"version": row["version"]}), str(zip_path), utc_now()),
        )
    return FileResponse(zip_path, filename=zip_path.name)


@router.post("/import")
async def import_zip(request: Request) -> dict:
    filename = unquote(request.headers.get("x-filename") or request.query_params.get("filename") or "style-pack.zip")
    data = await request.body()
    try:
        pack = import_pack(data, filename)
    except (ValueError, Exception) as exc:
        raise HTTPException(400, f"导入失败：{exc}") from exc
    return _serialize(pack)


@router.post("/{pack_id}/status")
async def update_status(pack_id: str, request: Request) -> dict:
    payload = await request.json()
    status = payload.get("status")
    if status not in {"published", "deprecated", "imported"}:
        raise HTTPException(400, "状态只能是 published、deprecated 或 imported。")
    if status == "published" and not payload.get("confirm"):
        raise HTTPException(400, "发布/回滚必须由用户显式确认。")
    with transaction() as conn:
        row = conn.execute("SELECT * FROM packs WHERE id=?", (pack_id,)).fetchone()
        if not row:
            raise HTTPException(404, "风格包不存在")
        manifest = json.loads(row["manifest"] or "{}")
        if status == "published":
            has_final = bool((manifest.get("evaluation") or {}).get("has_final_test"))
            was_published = row["status"] == "published"
            if not has_final and not was_published and not payload.get("allow_without_final"):
                raise HTTPException(409, "该包缺少最终测试报告，不能发布；请先完成冻结测试与人工确认。")
            conn.execute("UPDATE packs SET status='published', published_at=? WHERE id=?", (utc_now(), pack_id))
            conn.execute(
                "UPDATE packs SET status='deprecated' WHERE pack_key=? AND id!=? AND status='published'",
                (row["pack_key"], pack_id),
            )
            if row["job_id"] and not str(row["job_id"]).startswith("imported"):
                conn.execute(
                    "UPDATE training_jobs SET status='published', current_pack_id=?, current_pack_version=? WHERE id=?",
                    (pack_id, row["version"], row["job_id"]),
                )
        else:
            conn.execute("UPDATE packs SET status=? WHERE id=?", (status, pack_id))
        updated = conn.execute("SELECT * FROM packs WHERE id=?", (pack_id,)).fetchone()
    clear_cache(pack_id)
    return _serialize(dict(updated))
