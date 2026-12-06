from __future__ import annotations

import json
from typing import Any

import httpx
from fastapi import APIRouter, Request

from ..config import ENABLE_TEST_PROVIDER, ROLE_LABELS
from ..db import transaction
from ..security import decrypt_secret, encrypt_secret
from ..providers.client import sanitize_url
from ..util import new_id, redact_secrets, utc_now


router = APIRouter(prefix="/api/config", tags=["config"])


def _parse_extra(value: Any) -> dict[str, Any]:
    if isinstance(value, dict):
        return value
    if not value:
        return {}
    try:
        parsed = json.loads(str(value))
        return parsed if isinstance(parsed, dict) else {}
    except json.JSONDecodeError as exc:
        raise ValueError(f"自定义请求参数必须是 JSON 对象：{exc}") from exc


def _serialize(row: dict[str, Any]) -> dict[str, Any]:
    extra = row.get("extra_params") or "{}"
    try:
        extra = json.loads(extra)
    except json.JSONDecodeError:
        extra = {}
    return {
        "id": row["id"],
        "role": row["role"],
        "role_label": ROLE_LABELS.get(row["role"], row["role"]),
        "name": row["name"],
        "protocol": row["protocol"],
        "base_url": row.get("base_url") or "",
        "model": row.get("model") or "",
        "temperature": row.get("temperature"),
        "max_tokens": row.get("max_tokens"),
        "extra_params": extra,
        "enabled": bool(row.get("enabled", 1)),
        "api_key_set": bool(row.get("api_key_encrypted")),
        "api_key_preview": "已加密保存" if row.get("api_key_encrypted") else "未配置",
        "updated_at": row.get("updated_at"),
    }


@router.get("/roles")
def list_roles() -> dict[str, Any]:
    with transaction() as conn:
        rows = [dict(r) for r in conn.execute(
            "SELECT * FROM model_configs WHERE enabled=1 ORDER BY role, updated_at DESC"
        ).fetchall()]
    latest: dict[str, dict[str, Any]] = {}
    all_configs: dict[str, list[dict[str, Any]]] = {}
    for row in rows:
        data = _serialize(row)
        all_configs.setdefault(row["role"], []).append(data)
        latest.setdefault(row["role"], data)
    roles = []
    for role, label in ROLE_LABELS.items():
        roles.append({
            "role": role,
            "label": label,
            "configured": role in latest and bool(latest[role].get("base_url") and latest[role].get("model") and latest[role].get("api_key_set")),
            "config": latest.get(role),
            "configs": all_configs.get(role, []),
        })
    return {"roles": roles, "test_provider_enabled": ENABLE_TEST_PROVIDER}


@router.post("/models")
async def upsert_model(request: Request) -> dict[str, Any]:
    payload = await request.json()
    role = (payload.get("role") or "").strip()
    if role not in ROLE_LABELS:
        raise ValueError("未知模型角色。")
    config_id = (payload.get("id") or "").strip()
    api_key = (payload.get("api_key") or "").strip()
    extra = _parse_extra(payload.get("extra_params"))
    now = utc_now()

    with transaction() as conn:
        row = None
        if config_id:
            row = conn.execute("SELECT * FROM model_configs WHERE id=?", (config_id,)).fetchone()
        if row is None:
            row = conn.execute(
                "SELECT * FROM model_configs WHERE role=? AND enabled=1 ORDER BY updated_at DESC LIMIT 1",
                (role,),
            ).fetchone()
        if row is None:
            config_id = new_id("model")
            encrypted_key = encrypt_secret(api_key) if api_key else None
            conn.execute(
                """INSERT INTO model_configs(id,role,name,protocol,base_url,api_key_encrypted,model,
                   temperature,max_tokens,extra_params,enabled,created_at,updated_at)
                   VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (
                    config_id, role, payload.get("name") or ROLE_LABELS[role],
                    payload.get("protocol") or "openai_compatible", (payload.get("base_url") or "").strip(),
                    encrypted_key, (payload.get("model") or "").strip(),
                    float(payload.get("temperature", 0.4) or 0.4),
                    int(payload.get("max_tokens", 4096) or 4096),
                    json.dumps(extra, ensure_ascii=False), 1 if payload.get("enabled", True) else 0,
                    now, now,
                ),
            )
        else:
            config_id = row["id"]
            encrypted_key = row["api_key_encrypted"]
            if api_key and set(api_key) != {"•"} and not api_key.startswith("••"):
                encrypted_key = encrypt_secret(api_key)
            conn.execute(
                """UPDATE model_configs SET name=?, protocol=?, base_url=?, api_key_encrypted=?, model=?,
                   temperature=?, max_tokens=?, extra_params=?, enabled=?, updated_at=? WHERE id=?""",
                (
                    payload.get("name") or row["name"], payload.get("protocol") or row["protocol"],
                    (payload.get("base_url") or "").strip(), encrypted_key, (payload.get("model") or "").strip(),
                    float(payload.get("temperature", row["temperature"]) or 0.4),
                    int(payload.get("max_tokens", row["max_tokens"]) or 4096),
                    json.dumps(extra, ensure_ascii=False),
                    1 if payload.get("enabled", bool(row["enabled"])) else 0,
                    now, config_id,
                ),
            )
        updated = conn.execute("SELECT * FROM model_configs WHERE id=?", (config_id,)).fetchone()
        return _serialize(dict(updated))


@router.post("/sync")
async def sync_model_role(request: Request) -> dict[str, Any]:
    """将源角色的 Base URL、协议、模型名及加密 API Key 一键同步至目标角色（不回传明文 Key）。"""
    payload = await request.json()
    source_role = (payload.get("source_role") or "").strip()
    if source_role not in ROLE_LABELS:
        raise ValueError("未知源模型角色。")

    include_embedding = bool(payload.get("include_embedding", False))
    typed_key = (payload.get("api_key") or "").strip()
    if typed_key and (set(typed_key) == {"•"} or typed_key.startswith("••")):
        typed_key = ""

    base_url_in = (payload.get("base_url") or "").strip()
    model_in = (payload.get("model") or "").strip()
    protocol_in = (payload.get("protocol") or "").strip()
    temperature_in = payload.get("temperature")
    max_tokens_in = payload.get("max_tokens")
    extra_in = _parse_extra(payload.get("extra_params"))
    now = utc_now()

    with transaction() as conn:
        src_row = conn.execute(
            "SELECT * FROM model_configs WHERE role=? AND enabled=1 ORDER BY updated_at DESC LIMIT 1",
            (source_role,),
        ).fetchone()

        encrypted_key = encrypt_secret(typed_key) if typed_key else (src_row["api_key_encrypted"] if src_row else None)
        base_url = base_url_in or (src_row["base_url"] if src_row else "")
        model = model_in or (src_row["model"] if src_row else "")
        protocol = protocol_in or (src_row["protocol"] if src_row else "openai_compatible")
        temp_val = float(temperature_in if temperature_in is not None else (src_row["temperature"] if src_row else 0.4) or 0.4)
        max_tok_val = int(max_tokens_in if max_tokens_in is not None else (src_row["max_tokens"] if src_row else 4096) or 4096)
        extra_json = json.dumps(extra_in if payload.get("extra_params") is not None else (_parse_extra(src_row["extra_params"]) if src_row else {}), ensure_ascii=False)

        if not base_url:
            raise ValueError("请先填写 Base URL 后再同步。")
        if not encrypted_key and protocol != "openai_compatible_noauth":
            raise ValueError("源角色尚未输入或保存 API Key，请先在当前卡片填写 API Key 后再点击同步。")

        target_roles = [
            r for r in ROLE_LABELS
            if (include_embedding or r != "embedding" or r == source_role)
        ]

        synced: list[str] = []
        for target in target_roles:
            existing = conn.execute(
                "SELECT * FROM model_configs WHERE role=? AND enabled=1 ORDER BY updated_at DESC LIMIT 1",
                (target,),
            ).fetchone()
            is_emb_cross = (target == "embedding" and source_role != "embedding")
            target_model = (existing["model"] if (is_emb_cross and existing and existing["model"]) else ("" if is_emb_cross else model))
            if not target_model and not is_emb_cross and not model:
                raise ValueError("请先填写模型名后再同步至对话角色。")

            if existing is None:
                cid = new_id("model")
                conn.execute(
                    """INSERT INTO model_configs(id,role,name,protocol,base_url,api_key_encrypted,model,
                       temperature,max_tokens,extra_params,enabled,created_at,updated_at)
                       VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (
                        cid, target, ROLE_LABELS[target], protocol, base_url, encrypted_key, target_model,
                        temp_val if target == source_role else 0.4,
                        max_tok_val if target == source_role else 4096,
                        extra_json if target == source_role else "{}",
                        1, now, now,
                    ),
                )
            else:
                conn.execute(
                    """UPDATE model_configs SET protocol=?, base_url=?, api_key_encrypted=?, model=?,
                       temperature=?, max_tokens=?, extra_params=?, enabled=1, updated_at=? WHERE id=?""",
                    (
                        protocol, base_url, encrypted_key, target_model,
                        temp_val if target == source_role else float(existing["temperature"] or 0.4),
                        max_tok_val if target == source_role else int(existing["max_tokens"] or 4096),
                        extra_json if target == source_role else (existing["extra_params"] or "{}"),
                        now, existing["id"],
                    ),
                )
            synced.append(target)

    roles_data = list_roles()
    return {"ok": True, "synced_roles": synced, "roles": roles_data["roles"]}


@router.delete("/models/{config_id}")
def delete_model(config_id: str) -> dict[str, Any]:
    with transaction() as conn:
        conn.execute("DELETE FROM model_configs WHERE id=?", (config_id,))
    return {"ok": True, "id": config_id}


@router.post("/test")
async def test_connection(request: Request) -> dict[str, Any]:
    payload = await request.json()
    config_id = payload.get("id") or ""
    role_name = (payload.get("role") or "").strip()
    api_key = (payload.get("api_key") or "").strip()
    with transaction() as conn:
        row = conn.execute("SELECT * FROM model_configs WHERE id=?", (config_id,)).fetchone() if config_id else None
        if row is None and role_name:
            row = conn.execute(
                "SELECT * FROM model_configs WHERE role=? AND enabled=1 ORDER BY updated_at DESC LIMIT 1",
                (role_name,),
            ).fetchone()
    if row:
        row = dict(row)
        base_url = payload.get("base_url") or row.get("base_url")
        model = payload.get("model") or row.get("model")
        protocol = payload.get("protocol") or row.get("protocol")
        if not api_key or set(api_key) == {"•"}:
            api_key = decrypt_secret(row.get("api_key_encrypted")) or ""
    else:
        base_url = payload.get("base_url") or ""
        model = payload.get("model") or ""
        protocol = payload.get("protocol") or "openai_compatible"
    if not base_url or not model:
        return {"ok": False, "error": "请先填写 Base URL 和模型名。"}
    if not api_key and protocol != "openai_compatible_noauth":
        return {"ok": False, "error": "请先填写 API Key。"}

    base = base_url.rstrip("/")
    endpoint = "/embeddings" if payload.get("role") == "embedding" else "/chat/completions"
    if base.endswith("/chat/completions") or base.endswith("/embeddings"):
        url = base
    else:
        url = base + endpoint
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    if endpoint == "/embeddings":
        body = {"model": model, "input": ["连接测试"]}
    else:
        body = {"model": model, "messages": [{"role": "user", "content": "ping"}], "max_tokens": 8, "temperature": 0}
    try:
        with httpx.Client(timeout=30) as client:
            response = client.post(url, headers=headers, json=body)
        if response.status_code >= 400:
            return {"ok": False, "status_code": response.status_code, "error": redact_secrets(response.text[:1200], [api_key])}
        data = response.json()
        if endpoint == "/embeddings":
            ok = bool(data.get("data"))
            detail = "嵌入接口可用" if ok else "响应中没有 data"
        else:
            detail = (data.get("choices") or [{}])[0].get("message", {}).get("content", "")[:120]
            ok = bool(detail or data.get("choices"))
        return {"ok": ok, "status_code": response.status_code, "detail": detail, "model": model, "base_url": sanitize_url(base_url)}
    except Exception as exc:
        return {"ok": False, "error": redact_secrets(f"{type(exc).__name__}: {exc}", [api_key, url])}
