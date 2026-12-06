from __future__ import annotations

import os
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = Path(os.environ.get("QINNAN_DATA_DIR", PROJECT_ROOT / "data")).expanduser().resolve()
ORIGINAL_DIR = DATA_DIR / "originals"
JOB_DIR = DATA_DIR / "jobs"
PACK_DIR = DATA_DIR / "style_packs"
EXPORT_DIR = DATA_DIR / "exports"
IMPORT_DIR = DATA_DIR / "imports"
WEB_DIR = PROJECT_ROOT / "app" / "web"

for _path in (DATA_DIR, ORIGINAL_DIR, JOB_DIR, PACK_DIR, EXPORT_DIR, IMPORT_DIR):
    _path.mkdir(parents=True, exist_ok=True)

DB_PATH = DATA_DIR / "qinnan.db"
SECRET_FILE = DATA_DIR / "secret.key"
ENABLE_TEST_PROVIDER = os.environ.get("QINNAN_ENABLE_TEST_PROVIDER", "0") == "1"
APP_VERSION = "0.1.0"
MAX_UPLOAD_BYTES = int(os.environ.get("QINNAN_MAX_UPLOAD_BYTES", str(200 * 1024 * 1024)))

ROLE_LABELS = {
    "normal_translation": "普通翻译模型（外文→自然现代中文）",
    "modern_transcription": "普通中文转写模型（作家原文→合成现代中文）",
    "style_analysis": "风格分析模型（候选规则提取）",
    "stylistic_translation": "风格化翻译模型（普通中文→目标作家风格）",
    "evaluation": "评价模型（辅助比较，不能替代人工盲评）",
    "embedding": "嵌入模型（可选；未配置时使用本地词法检索）",
}

GENERATIVE_ROLES = {
    "normal_translation",
    "modern_transcription",
    "style_analysis",
    "stylistic_translation",
    "evaluation",
}

WRITER_PRESETS = {
    "lin_shu": {
        "writer_name": "林纾",
        "goal_type": "translator",
        "flow_type": "two_stage_required",
        "periods": ["早期", "成熟期", "晚期"],
        "scenes": ["叙述", "对话", "心理", "动作", "景物", "幽默", "抒情", "议论"],
    }
}
