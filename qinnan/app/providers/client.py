from __future__ import annotations

import json
import time
from typing import Any
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

import httpx

from ..db import transaction
from ..security import decrypt_secret
from ..util import new_id, redact_secrets, utc_now
from .errors import ModelNotConfiguredError, ProviderCallError


ROLE_PURPOSE = {
    "normal_translation": "normal_translation",
    "modern_transcription": "modern_transcription",
    "style_analysis": "style_analysis",
    "stylistic_translation": "stylistic_translation",
    "evaluation": "evaluation",
    "embedding": "embedding",
}


def sanitize_url(url: str) -> str:
    if not url:
        return ""
    try:
        parts = urlsplit(url)
        query = [
            (key, "***REDACTED***" if key.lower() in {"key", "api_key", "apikey", "token", "access_token"} else value)
            for key, value in parse_qsl(parts.query, keep_blank_values=True)
        ]
        netloc = parts.netloc
        if "@" in netloc:
            userinfo, host = netloc.rsplit("@", 1)
            if ":" in userinfo:
                userinfo = userinfo.split(":", 1)[0] + ":***"
            netloc = f"{userinfo}@{host}"
        return urlunsplit((parts.scheme, netloc, parts.path, urlencode(query), parts.fragment))
    except Exception:
        return redact_secrets(url)


def get_config(config_id: str = "", role: str = "") -> dict[str, Any] | None:
    with transaction() as conn:
        row = None
        if config_id:
            row = conn.execute("SELECT * FROM model_configs WHERE id=? AND enabled=1", (config_id,)).fetchone()
        elif role:
            row = conn.execute(
                "SELECT * FROM model_configs WHERE role=? AND enabled=1 ORDER BY updated_at DESC LIMIT 1",
                (role,),
            ).fetchone()
        return dict(row) if row else None


def list_configs() -> list[dict[str, Any]]:
    with transaction() as conn:
        rows = conn.execute("SELECT * FROM model_configs ORDER BY role, updated_at DESC").fetchall()
        return [dict(row) for row in rows]


def _prepare_config(role: str, config_id: str = "") -> tuple[dict[str, Any], str]:
    config = get_config(config_id=config_id, role=role)
    if not config:
        raise ModelNotConfiguredError(
            f"尚未配置「{role}」角色的模型。请先在“API 与模型配置”中填写 Base URL、模型名和 API Key；"
            "系统不会使用任何默认生成模型。"
        )
    api_key = decrypt_secret(config.get("api_key_encrypted")) or ""
    missing = []
    if not config.get("base_url"):
        missing.append("Base URL")
    if not config.get("model"):
        missing.append("模型名")
    if not api_key and config.get("protocol") != "openai_compatible_noauth":
        missing.append("API Key")
    if missing:
        raise ModelNotConfiguredError(
            f"「{role}」模型配置不完整，缺少：{ '、'.join(missing) }。请补全后再执行生成步骤。"
        )
    config["_api_key"] = api_key
    return config, api_key


def _endpoint(base_url: str, path: str) -> str:
    base = base_url.rstrip("/")
    if base.endswith(path):
        return base
    if base.endswith("/v1"):
        return base + path
    # Some users paste https://host/v1/ or a gateway prefix; append conservatively.
    return base + path


def _record_call(record: dict[str, Any]) -> str:
    call_id = new_id("call")
    with transaction() as conn:
        conn.execute(
            """INSERT INTO model_calls(id,created_at,purpose,job_type,job_id,ref_id,stage,provider_name,
               protocol,base_url,model,pack_id,pack_version,request_json,response_text,status,error,
               prompt_tokens,completion_tokens,total_tokens,latency_ms)
               VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                call_id,
                utc_now(),
                record.get("purpose", ""),
                record.get("job_type", ""),
                record.get("job_id", ""),
                record.get("ref_id", ""),
                record.get("stage", ""),
                record.get("provider_name", record.get("name", "")),
                record.get("protocol", "openai_compatible"),
                sanitize_url(record.get("base_url", "")),
                record.get("model", ""),
                record.get("pack_id", ""),
                record.get("pack_version", ""),
                record.get("request_json", ""),
                record.get("response_text", ""),
                record.get("status", "success"),
                record.get("error", ""),
                int(record.get("prompt_tokens", 0) or 0),
                int(record.get("completion_tokens", 0) or 0),
                int(record.get("total_tokens", 0) or 0),
                int(record.get("latency_ms", 0) or 0),
            ),
        )
    return call_id


def chat_completion(
    role: str,
    messages: list[dict[str, str]],
    *,
    job_type: str = "",
    job_id: str = "",
    ref_id: str = "",
    stage: str = "",
    purpose: str = "",
    config_id: str = "",
    temperature: float | None = None,
    max_tokens: int | None = None,
    pack_id: str = "",
    pack_version: str = "",
    extra_body: dict[str, Any] | None = None,
    timeout: float = 240.0,
) -> dict[str, Any]:
    config, api_key = _prepare_config(role, config_id)
    extra = {}
    try:
        extra = json.loads(config.get("extra_params") or "{}")
        if not isinstance(extra, dict):
            extra = {}
    except json.JSONDecodeError:
        extra = {}
    if extra_body:
        extra.update(extra_body)
    extra.pop("api_key", None)
    extra.pop("authorization", None)

    body: dict[str, Any] = {
        "model": config.get("model"),
        "messages": messages,
        "temperature": float(config.get("temperature") if temperature is None else temperature),
    }
    token_limit = max_tokens or config.get("max_tokens")
    if token_limit:
        body["max_tokens"] = int(token_limit)
    # User-supplied custom parameters may override the defaults above.
    for key, value in extra.items():
        if key not in {"temperature", "max_tokens", "model", "messages"}:
            body[key] = value
    if "temperature" in extra:
        body["temperature"] = extra["temperature"]
    if "max_tokens" in extra:
        body["max_tokens"] = extra["max_tokens"]

    url = _endpoint(config.get("base_url", ""), "/chat/completions")
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"}
    started = time.monotonic()
    safe_request = json.dumps(
        {"url": sanitize_url(url), "body": body}, ensure_ascii=False, default=str
    )
    try:
        with httpx.Client(timeout=timeout) as client:
            response = client.post(url, headers=headers, json=body)
        latency = int((time.monotonic() - started) * 1000)
        if response.status_code >= 400:
            error_text = redact_secrets(response.text[:3000], [api_key])
            call_id = _record_call(
                {
                    "purpose": purpose or ROLE_PURPOSE.get(role, role),
                    "job_type": job_type,
                    "job_id": job_id,
                    "ref_id": ref_id,
                    "stage": stage,
                    "name": config.get("name", ""),
                    "protocol": config.get("protocol", ""),
                    "base_url": config.get("base_url", ""),
                    "model": config.get("model", ""),
                    "pack_id": pack_id,
                    "pack_version": pack_version,
                    "request_json": safe_request,
                    "status": "error",
                    "error": f"HTTP {response.status_code}: {error_text[:1800]}",
                    "latency_ms": latency,
                }
            )
            raise ProviderCallError(
                f"模型接口返回 {response.status_code}：{error_text[:800]}（调用记录 {call_id}）"
            )
        data = response.json()
        content = ""
        try:
            content = data["choices"][0]["message"]["content"] or ""
        except (KeyError, IndexError, TypeError):
            content = data.get("output_text") or ""
        if not content:
            raise ProviderCallError("模型返回为空或响应结构不是 OpenAI Chat Completions 格式。")
        usage = data.get("usage") or {}
        call_id = _record_call(
            {
                "purpose": purpose or ROLE_PURPOSE.get(role, role),
                "job_type": job_type,
                "job_id": job_id,
                "ref_id": ref_id,
                "stage": stage,
                "name": config.get("name", ""),
                "protocol": config.get("protocol", ""),
                "base_url": config.get("base_url", ""),
                "model": config.get("model", ""),
                "pack_id": pack_id,
                "pack_version": pack_version,
                "request_json": safe_request,
                "response_text": content[:100000],
                "status": "success",
                "prompt_tokens": usage.get("prompt_tokens", 0),
                "completion_tokens": usage.get("completion_tokens", 0),
                "total_tokens": usage.get("total_tokens", 0),
                "latency_ms": latency,
            }
        )
        return {
            "text": content,
            "raw": data,
            "call_id": call_id,
            "model": config.get("model", ""),
            "config_id": config["id"],
            "provider_name": config.get("name", ""),
            "usage": usage,
            "latency_ms": latency,
        }
    except ModelNotConfiguredError:
        raise
    except ProviderCallError:
        raise
    except httpx.HTTPError as exc:
        latency = int((time.monotonic() - started) * 1000)
        error = redact_secrets(f"{type(exc).__name__}: {exc}", [api_key, url])
        call_id = _record_call(
            {
                "purpose": purpose or ROLE_PURPOSE.get(role, role),
                "job_type": job_type,
                "job_id": job_id,
                "ref_id": ref_id,
                "stage": stage,
                "name": config.get("name", ""),
                "protocol": config.get("protocol", ""),
                "base_url": config.get("base_url", ""),
                "model": config.get("model", ""),
                "request_json": safe_request,
                "status": "error",
                "error": error[:1800],
                "latency_ms": latency,
            }
        )
        raise ProviderCallError(f"调用模型接口失败：{error[:900]}（调用记录 {call_id}）") from exc


def embeddings(
    texts: list[str],
    *,
    config_id: str = "",
    job_type: str = "",
    job_id: str = "",
) -> tuple[list[list[float]] | None, dict[str, Any]]:
    """Return embeddings when configured; otherwise None to signal local fallback."""
    config = get_config(config_id=config_id, role="embedding")
    if not config or not config.get("base_url") or not config.get("model"):
        return None, {"backend": "local_lexical_v1", "reason": "未配置嵌入模型，使用本地词法检索。"}
    api_key = decrypt_secret(config.get("api_key_encrypted")) or ""
    if not api_key:
        return None, {"backend": "local_lexical_v1", "reason": "嵌入模型缺少 API Key，使用本地词法检索。"}
    url = _endpoint(config["base_url"], "/embeddings")
    started = time.monotonic()
    try:
        with httpx.Client(timeout=240) as client:
            response = client.post(
                url,
                headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
                json={"model": config["model"], "input": texts},
            )
        if response.status_code >= 400:
            raise ProviderCallError(redact_secrets(response.text[:1000], [api_key]))
        data = response.json()
        vectors = [item["embedding"] for item in sorted(data["data"], key=lambda x: x.get("index", 0))]
        call_id = _record_call(
            {
                "purpose": "embedding",
                "job_type": job_type,
                "job_id": job_id,
                "stage": "embedding",
                "name": config.get("name", ""),
                "base_url": config.get("base_url", ""),
                "model": config.get("model", ""),
                "request_json": json.dumps({"url": sanitize_url(url), "input_count": len(texts)}, ensure_ascii=False),
                "response_text": f"embedded {len(vectors)} texts",
                "status": "success",
                "latency_ms": int((time.monotonic() - started) * 1000),
            }
        )
        return vectors, {"backend": "cloud_embedding", "model": config["model"], "call_id": call_id}
    except Exception as exc:
        message = redact_secrets(str(exc), [api_key])
        _record_call(
            {
                "purpose": "embedding",
                "job_type": job_type,
                "job_id": job_id,
                "stage": "embedding",
                "name": config.get("name", ""),
                "base_url": config.get("base_url", ""),
                "model": config.get("model", ""),
                "request_json": json.dumps({"url": sanitize_url(url), "input_count": len(texts)}, ensure_ascii=False),
                "status": "error",
                "error": message[:1500],
            }
        )
        # Degrade rather than block the entire local pipeline.
        return None, {"backend": "local_lexical_v1", "reason": f"嵌入接口失败，已降级：{message[:300]}"}
