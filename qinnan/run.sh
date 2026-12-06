#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export QINNAN_HOST="${QINNAN_HOST:-127.0.0.1}"
export QINNAN_PORT="${QINNAN_PORT:-8765}"
echo "琴南翻译器启动中：http://${QINNAN_HOST}:${QINNAN_PORT}"
exec python3 -m uvicorn app.main:app --host "${QINNAN_HOST}" --port "${QINNAN_PORT}"
