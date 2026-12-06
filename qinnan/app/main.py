from __future__ import annotations

import os

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from .api import (
    common_routes,
    config_routes,
    evaluation_routes,
    files_routes,
    pack_routes,
    research_routes,
    training_routes,
    translation_routes,
)
from .config import WEB_DIR
from .db import init_db
from .parsers.detector import UnsupportedFormatError
from .providers.errors import ModelNotConfiguredError, ProviderCallError


init_db()

app = FastAPI(title="琴南翻译器", version="0.1.0", docs_url="/api/docs", openapi_url="/api/openapi.json")


@app.exception_handler(ModelNotConfiguredError)
async def missing_model_handler(request: Request, exc: ModelNotConfiguredError) -> JSONResponse:
    return JSONResponse(status_code=503, content={"detail": str(exc), "code": "model_not_configured"})


@app.exception_handler(ProviderCallError)
async def provider_error_handler(request: Request, exc: ProviderCallError) -> JSONResponse:
    return JSONResponse(status_code=502, content={"detail": str(exc), "code": "provider_error"})


@app.exception_handler(UnsupportedFormatError)
async def unsupported_handler(request: Request, exc: UnsupportedFormatError) -> JSONResponse:
    return JSONResponse(status_code=415, content={"detail": str(exc), "code": "unsupported_format"})


@app.exception_handler(FileNotFoundError)
async def not_found_handler(request: Request, exc: FileNotFoundError) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": str(exc) or "资源不存在", "code": "not_found"})


@app.exception_handler(ValueError)
async def value_error_handler(request: Request, exc: ValueError) -> JSONResponse:
    return JSONResponse(status_code=400, content={"detail": str(exc), "code": "bad_request"})


@app.exception_handler(RuntimeError)
async def runtime_error_handler(request: Request, exc: RuntimeError) -> JSONResponse:
    message = str(exc)
    status_code = 409 if any(word in message for word in ("不能", "请先", "已在", "已运行", "冲突", "冻结", "重复")) else 400
    return JSONResponse(status_code=status_code, content={"detail": message, "code": "runtime_error"})


for module in (
    common_routes,
    config_routes,
    files_routes,
    training_routes,
    pack_routes,
    research_routes,
    translation_routes,
    evaluation_routes,
):
    app.include_router(module.router)


@app.get("/api")
def api_root() -> dict[str, str]:
    return {"name": "琴南翻译器 API", "docs": "/api/docs", "health": "/api/health"}


if WEB_DIR.exists():
    app.mount("/", StaticFiles(directory=str(WEB_DIR), html=True), name="web")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=os.environ.get("QINNAN_HOST", "127.0.0.1"),
        port=int(os.environ.get("QINNAN_PORT", "8765")),
        reload=False,
    )
