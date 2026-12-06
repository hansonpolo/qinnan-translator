from __future__ import annotations

import shutil
import sqlite3
from contextlib import contextmanager
from typing import Any, Iterator

from .config import DB_PATH, PROJECT_ROOT
from .util import json_dumps, utc_now


SCHEMA_SQL = r"""
PRAGMA journal_mode=WAL;
PRAGMA foreign_keys=ON;

CREATE TABLE IF NOT EXISTS model_configs (
  id TEXT PRIMARY KEY,
  role TEXT NOT NULL,
  name TEXT NOT NULL,
  protocol TEXT NOT NULL DEFAULT 'openai_compatible',
  base_url TEXT DEFAULT '',
  api_key_encrypted TEXT,
  model TEXT DEFAULT '',
  temperature REAL DEFAULT 0.4,
  max_tokens INTEGER DEFAULT 4096,
  extra_params TEXT DEFAULT '{}',
  enabled INTEGER NOT NULL DEFAULT 1,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS files (
  id TEXT PRIMARY KEY,
  kind TEXT NOT NULL,
  original_name TEXT NOT NULL,
  storage_path TEXT NOT NULL,
  sha256 TEXT NOT NULL,
  detected_type TEXT NOT NULL DEFAULT 'unknown',
  ext TEXT DEFAULT '',
  size_bytes INTEGER NOT NULL DEFAULT 0,
  page_count INTEGER NOT NULL DEFAULT 0,
  status TEXT NOT NULL DEFAULT 'uploaded',
  error TEXT DEFAULT '',
  metadata TEXT DEFAULT '{}',
  duplicate_of TEXT DEFAULT '',
  excluded INTEGER NOT NULL DEFAULT 0,
  exclude_reason TEXT DEFAULT '',
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_files_kind ON files(kind, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_files_hash ON files(sha256);

CREATE TABLE IF NOT EXISTS pages (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  file_id TEXT NOT NULL,
  page_index INTEGER NOT NULL,
  page_label TEXT DEFAULT '',
  text_layer TEXT DEFAULT '',
  ocr_text TEXT DEFAULT '',
  manual_text TEXT DEFAULT '',
  source_mode TEXT DEFAULT 'none',
  ocr_status TEXT DEFAULT 'not_needed',
  chapter_title TEXT DEFAULT '',
  work_title TEXT DEFAULT '',
  metadata TEXT DEFAULT '{}',
  updated_at TEXT NOT NULL,
  UNIQUE(file_id, page_index)
);
CREATE INDEX IF NOT EXISTS idx_pages_file ON pages(file_id, page_index);

CREATE TABLE IF NOT EXISTS segments (
  id TEXT PRIMARY KEY,
  file_id TEXT NOT NULL,
  work_id TEXT DEFAULT '',
  work_title TEXT DEFAULT '',
  chapter TEXT DEFAULT '',
  page_start INTEGER DEFAULT 0,
  page_end INTEGER DEFAULT 0,
  para_index INTEGER DEFAULT 0,
  text_raw TEXT DEFAULT '',
  text_clean TEXT DEFAULT '',
  content_class TEXT DEFAULT 'unknown',
  scene_tags TEXT DEFAULT '[]',
  include INTEGER NOT NULL DEFAULT 1,
  exclude_reason TEXT DEFAULT '',
  fingerprint TEXT DEFAULT '',
  metadata TEXT DEFAULT '{}',
  created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_segments_file ON segments(file_id, page_start);
CREATE INDEX IF NOT EXISTS idx_segments_work ON segments(work_id);

CREATE TABLE IF NOT EXISTS training_jobs (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  writer_name TEXT NOT NULL,
  writer_key TEXT NOT NULL,
  goal_type TEXT NOT NULL DEFAULT 'translator',
  flow_type TEXT NOT NULL DEFAULT 'two_stage_required',
  status TEXT NOT NULL DEFAULT 'draft',
  stage TEXT DEFAULT '',
  progress REAL NOT NULL DEFAULT 0,
  config TEXT DEFAULT '{}',
  scope TEXT DEFAULT '{}',
  counts TEXT DEFAULT '{}',
  error TEXT DEFAULT '',
  current_pack_id TEXT DEFAULT '',
  current_pack_version TEXT DEFAULT '',
  test_locked INTEGER NOT NULL DEFAULT 0,
  test_used_for_tuning INTEGER NOT NULL DEFAULT 0,
  parent_job_id TEXT DEFAULT '',
  created_at TEXT NOT NULL,
  started_at TEXT DEFAULT '',
  updated_at TEXT NOT NULL,
  finished_at TEXT DEFAULT ''
);
CREATE INDEX IF NOT EXISTS idx_training_status ON training_jobs(status, created_at DESC);

CREATE TABLE IF NOT EXISTS job_steps (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  job_id TEXT NOT NULL,
  step_key TEXT NOT NULL,
  step_order INTEGER NOT NULL,
  label TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending',
  progress REAL NOT NULL DEFAULT 0,
  stats TEXT DEFAULT '{}',
  artifacts TEXT DEFAULT '{}',
  error TEXT DEFAULT '',
  attempts INTEGER NOT NULL DEFAULT 0,
  started_at TEXT DEFAULT '',
  finished_at TEXT DEFAULT '',
  created_at TEXT NOT NULL DEFAULT '',
  UNIQUE(job_id, step_key)
);

CREATE TABLE IF NOT EXISTS job_files (
  job_id TEXT NOT NULL,
  file_id TEXT NOT NULL,
  original_name TEXT DEFAULT '',
  sha256 TEXT DEFAULT '',
  scope TEXT DEFAULT '{}',
  report TEXT DEFAULT '{}',
  PRIMARY KEY(job_id, file_id)
);

CREATE TABLE IF NOT EXISTS job_segments (
  id TEXT PRIMARY KEY,
  job_id TEXT NOT NULL,
  segment_id TEXT DEFAULT '',
  file_id TEXT NOT NULL,
  work_id TEXT DEFAULT '',
  work_title TEXT DEFAULT '',
  chapter TEXT DEFAULT '',
  page_start INTEGER DEFAULT 0,
  page_end INTEGER DEFAULT 0,
  para_index INTEGER DEFAULT 0,
  raw_text TEXT DEFAULT '',
  clean_text TEXT DEFAULT '',
  content_class TEXT DEFAULT 'unknown',
  scene_tags TEXT DEFAULT '[]',
  include INTEGER NOT NULL DEFAULT 1,
  exclude_reason TEXT DEFAULT '',
  fingerprint TEXT DEFAULT '',
  split TEXT DEFAULT '',
  metadata TEXT DEFAULT '{}',
  created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_job_seg_job ON job_segments(job_id, split);
CREATE INDEX IF NOT EXISTS idx_job_seg_work ON job_segments(job_id, work_id);

CREATE TABLE IF NOT EXISTS dataset_units (
  id TEXT PRIMARY KEY,
  job_id TEXT NOT NULL,
  split TEXT NOT NULL,
  unit_type TEXT NOT NULL DEFAULT 'work',
  work_id TEXT DEFAULT '',
  work_title TEXT DEFAULT '',
  chapter TEXT DEFAULT '',
  file_id TEXT DEFAULT '',
  page_start INTEGER DEFAULT 0,
  page_end INTEGER DEFAULT 0,
  segment_ids TEXT DEFAULT '[]',
  char_count INTEGER DEFAULT 0,
  fingerprint TEXT DEFAULT '',
  assignment_reason TEXT DEFAULT '',
  limitation TEXT DEFAULT '',
  created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_units_job ON dataset_units(job_id, split);

CREATE TABLE IF NOT EXISTS leakage_checks (
  id TEXT PRIMARY KEY,
  job_id TEXT NOT NULL,
  check_type TEXT NOT NULL,
  severity TEXT NOT NULL DEFAULT 'info',
  payload TEXT DEFAULT '{}',
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS pairs (
  id TEXT PRIMARY KEY,
  job_id TEXT NOT NULL,
  split TEXT NOT NULL DEFAULT 'train',
  modern_text TEXT NOT NULL,
  target_text TEXT NOT NULL,
  target_segment_id TEXT DEFAULT '',
  source_file_id TEXT DEFAULT '',
  work_title TEXT DEFAULT '',
  chapter TEXT DEFAULT '',
  page_start INTEGER DEFAULT 0,
  page_end INTEGER DEFAULT 0,
  scene_tags TEXT DEFAULT '[]',
  transcription_config_id TEXT DEFAULT '',
  model_name TEXT DEFAULT '',
  is_generative INTEGER NOT NULL DEFAULT 0,
  method TEXT DEFAULT '',
  qc_status TEXT NOT NULL DEFAULT 'pending',
  qc_issues TEXT DEFAULT '[]',
  fingerprint_modern TEXT DEFAULT '',
  fingerprint_target TEXT DEFAULT '',
  metadata TEXT DEFAULT '{}',
  created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_pairs_job ON pairs(job_id, split, qc_status);

CREATE TABLE IF NOT EXISTS rules (
  id TEXT PRIMARY KEY,
  job_id TEXT NOT NULL,
  pack_id TEXT DEFAULT '',
  rule_code TEXT NOT NULL,
  writer_key TEXT NOT NULL,
  name TEXT NOT NULL,
  trigger_scene TEXT DEFAULT '',
  input_features TEXT DEFAULT '',
  action TEXT NOT NULL,
  positive_example TEXT DEFAULT '',
  modern_example TEXT DEFAULT '',
  source_work TEXT DEFAULT '',
  source_chapter TEXT DEFAULT '',
  source_page TEXT DEFAULT '',
  source_segment_id TEXT DEFAULT '',
  support_count INTEGER DEFAULT 1,
  distinct_works INTEGER DEFAULT 1,
  period_scope TEXT DEFAULT '',
  genre_scope TEXT DEFAULT '',
  exclusions TEXT DEFAULT '',
  counter_examples TEXT DEFAULT '',
  evidence_level TEXT DEFAULT 'unverified',
  confidence REAL DEFAULT 0.2,
  status TEXT NOT NULL DEFAULT 'candidate',
  extraction_method TEXT DEFAULT 'llm',
  evidence TEXT DEFAULT '{}',
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_rules_job ON rules(job_id, status, evidence_level);
CREATE INDEX IF NOT EXISTS idx_rules_pack ON rules(pack_id);

CREATE TABLE IF NOT EXISTS exemplars (
  id TEXT PRIMARY KEY,
  job_id TEXT NOT NULL,
  pack_id TEXT DEFAULT '',
  segment_id TEXT DEFAULT '',
  pair_id TEXT DEFAULT '',
  modern_text TEXT DEFAULT '',
  target_text TEXT NOT NULL,
  context_text TEXT DEFAULT '',
  work_title TEXT DEFAULT '',
  chapter TEXT DEFAULT '',
  page_start INTEGER DEFAULT 0,
  page_end INTEGER DEFAULT 0,
  scene_tags TEXT DEFAULT '[]',
  period TEXT DEFAULT '',
  genre TEXT DEFAULT '',
  fingerprint TEXT DEFAULT '',
  created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_exemplars_job ON exemplars(job_id);
CREATE INDEX IF NOT EXISTS idx_exemplars_pack ON exemplars(pack_id);

CREATE TABLE IF NOT EXISTS packs (
  id TEXT PRIMARY KEY,
  pack_key TEXT NOT NULL,
  writer_name TEXT NOT NULL,
  writer_key TEXT NOT NULL,
  version TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'candidate',
  root_path TEXT NOT NULL,
  manifest TEXT DEFAULT '{}',
  component_hash TEXT DEFAULT '',
  job_id TEXT DEFAULT '',
  parent_pack_id TEXT DEFAULT '',
  flow_type TEXT DEFAULT 'two_stage_required',
  generation_mode TEXT DEFAULT '{}',
  test_locked INTEGER NOT NULL DEFAULT 0,
  is_test_artifact INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL,
  published_at TEXT DEFAULT '',
  UNIQUE(pack_key, version)
);
CREATE INDEX IF NOT EXISTS idx_packs_writer ON packs(writer_key, status, created_at DESC);

CREATE TABLE IF NOT EXISTS evaluation_runs (
  id TEXT PRIMARY KEY,
  job_id TEXT DEFAULT '',
  translation_job_id TEXT DEFAULT '',
  pack_id TEXT DEFAULT '',
  kind TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'running',
  split TEXT DEFAULT '',
  config TEXT DEFAULT '{}',
  summary TEXT DEFAULT '{}',
  report_path TEXT DEFAULT '',
  test_set_reused INTEGER NOT NULL DEFAULT 0,
  model_roles TEXT DEFAULT '{}',
  created_at TEXT NOT NULL,
  finished_at TEXT DEFAULT ''
);
CREATE INDEX IF NOT EXISTS idx_eval_runs_job ON evaluation_runs(job_id, kind, created_at DESC);

CREATE TABLE IF NOT EXISTS evaluation_cases (
  id TEXT PRIMARY KEY,
  run_id TEXT NOT NULL,
  case_index INTEGER NOT NULL,
  split TEXT DEFAULT '',
  input_text TEXT DEFAULT '',
  reference_text TEXT DEFAULT '',
  source_segment_id TEXT DEFAULT '',
  source_locator TEXT DEFAULT '{}',
  metrics TEXT DEFAULT '{}',
  created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_cases_run ON evaluation_cases(run_id, case_index);

CREATE TABLE IF NOT EXISTS evaluation_outputs (
  id TEXT PRIMARY KEY,
  case_id TEXT NOT NULL,
  run_id TEXT NOT NULL,
  arm TEXT NOT NULL,
  text TEXT DEFAULT '',
  model_config_id TEXT DEFAULT '',
  model_name TEXT DEFAULT '',
  pack_id TEXT DEFAULT '',
  retrieved_rule_ids TEXT DEFAULT '[]',
  retrieved_exemplar_ids TEXT DEFAULT '[]',
  metrics TEXT DEFAULT '{}',
  call_id TEXT DEFAULT '',
  error TEXT DEFAULT '',
  created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_outputs_case ON evaluation_outputs(case_id);
CREATE INDEX IF NOT EXISTS idx_outputs_run ON evaluation_outputs(run_id, arm);

CREATE TABLE IF NOT EXISTS blind_sessions (
  id TEXT PRIMARY KEY,
  evaluation_run_id TEXT NOT NULL,
  title TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'open',
  mapping TEXT DEFAULT '{}',
  dimensions TEXT DEFAULT '[]',
  created_at TEXT NOT NULL,
  revealed_at TEXT DEFAULT ''
);

CREATE TABLE IF NOT EXISTS blind_reviews (
  id TEXT PRIMARY KEY,
  session_id TEXT NOT NULL,
  case_id TEXT NOT NULL,
  reviewer_name TEXT DEFAULT '',
  scores TEXT DEFAULT '{}',
  comment TEXT DEFAULT '',
  created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_reviews_session ON blind_reviews(session_id);

CREATE TABLE IF NOT EXISTS translation_jobs (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  source_file_id TEXT NOT NULL,
  pack_id TEXT DEFAULT '',
  pack_key TEXT DEFAULT '',
  pack_version TEXT DEFAULT '',
  writer_name TEXT DEFAULT '',
  flow_type TEXT DEFAULT 'two_stage_required',
  source_lang TEXT DEFAULT 'auto',
  target_lang TEXT DEFAULT 'zh-CN',
  status TEXT NOT NULL DEFAULT 'draft',
  stage TEXT DEFAULT '',
  progress REAL NOT NULL DEFAULT 0,
  config TEXT DEFAULT '{}',
  counts TEXT DEFAULT '{}',
  glossary TEXT DEFAULT '{}',
  context_summary TEXT DEFAULT '',
  error TEXT DEFAULT '',
  created_at TEXT NOT NULL,
  started_at TEXT DEFAULT '',
  updated_at TEXT NOT NULL,
  finished_at TEXT DEFAULT ''
);
CREATE INDEX IF NOT EXISTS idx_translation_status ON translation_jobs(status, created_at DESC);

CREATE TABLE IF NOT EXISTS translation_chunks (
  id TEXT PRIMARY KEY,
  job_id TEXT NOT NULL,
  chunk_index INTEGER NOT NULL,
  chapter TEXT DEFAULT '',
  page_start INTEGER DEFAULT 0,
  page_end INTEGER DEFAULT 0,
  source_text TEXT DEFAULT '',
  normal_text TEXT DEFAULT '',
  styled_text TEXT DEFAULT '',
  status TEXT NOT NULL DEFAULT 'pending',
  error TEXT DEFAULT '',
  attempts INTEGER NOT NULL DEFAULT 0,
  context_used TEXT DEFAULT '{}',
  retrieval TEXT DEFAULT '{}',
  consistency TEXT DEFAULT '{}',
  call_ids TEXT DEFAULT '[]',
  fingerprint TEXT DEFAULT '',
  updated_at TEXT NOT NULL,
  UNIQUE(job_id, chunk_index)
);
CREATE INDEX IF NOT EXISTS idx_chunks_job ON translation_chunks(job_id, chunk_index);

CREATE TABLE IF NOT EXISTS model_calls (
  id TEXT PRIMARY KEY,
  created_at TEXT NOT NULL,
  purpose TEXT NOT NULL,
  job_type TEXT DEFAULT '',
  job_id TEXT DEFAULT '',
  ref_id TEXT DEFAULT '',
  stage TEXT DEFAULT '',
  provider_name TEXT DEFAULT '',
  protocol TEXT DEFAULT '',
  base_url TEXT DEFAULT '',
  model TEXT DEFAULT '',
  pack_id TEXT DEFAULT '',
  pack_version TEXT DEFAULT '',
  request_json TEXT DEFAULT '',
  response_text TEXT DEFAULT '',
  status TEXT DEFAULT 'success',
  error TEXT DEFAULT '',
  prompt_tokens INTEGER DEFAULT 0,
  completion_tokens INTEGER DEFAULT 0,
  total_tokens INTEGER DEFAULT 0,
  latency_ms INTEGER DEFAULT 0
);
CREATE INDEX IF NOT EXISTS idx_calls_job ON model_calls(job_id, created_at);
CREATE INDEX IF NOT EXISTS idx_calls_purpose ON model_calls(purpose, created_at);

CREATE TABLE IF NOT EXISTS job_logs (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  job_type TEXT NOT NULL,
  job_id TEXT NOT NULL,
  level TEXT NOT NULL DEFAULT 'info',
  message TEXT NOT NULL,
  created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_logs_job ON job_logs(job_type, job_id, id);

CREATE TABLE IF NOT EXISTS artifacts (
  id TEXT PRIMARY KEY,
  job_type TEXT NOT NULL,
  job_id TEXT NOT NULL,
  step_key TEXT DEFAULT '',
  kind TEXT NOT NULL,
  label TEXT DEFAULT '',
  path TEXT NOT NULL,
  metadata TEXT DEFAULT '{}',
  created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_artifacts_job ON artifacts(job_type, job_id);

CREATE TABLE IF NOT EXISTS exports (
  id TEXT PRIMARY KEY,
  job_type TEXT NOT NULL,
  job_id TEXT NOT NULL,
  format TEXT NOT NULL,
  options TEXT DEFAULT '{}',
  path TEXT NOT NULL,
  created_at TEXT NOT NULL
);
"""


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, timeout=30, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    conn.execute("PRAGMA busy_timeout=30000")
    return conn


@contextmanager
def transaction() -> Iterator[sqlite3.Connection]:
    conn = connect()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db() -> None:
    # The repository contains a sanitized seed, never a runtime database. On the
    # first default-location launch, copy it to the ignored local database. Tests
    # and custom QINNAN_DATA_DIR deployments start isolated/empty as before.
    default_db = (PROJECT_ROOT / "data" / "qinnan.db").resolve()
    seed_db = PROJECT_ROOT / "seed" / "qinnan.seed.db"
    if not DB_PATH.exists() and DB_PATH.resolve() == default_db and seed_db.is_file():
        DB_PATH.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(seed_db, DB_PATH)
    with transaction() as conn:
        conn.executescript(SCHEMA_SQL)
        existing_columns = {
            row["name"] for row in conn.execute("PRAGMA table_info(pairs)").fetchall()
        }
        if "metadata" not in existing_columns:
            conn.execute("ALTER TABLE pairs ADD COLUMN metadata TEXT DEFAULT '{}'")
        step_columns = {row["name"] for row in conn.execute("PRAGMA table_info(job_steps)").fetchall()}
        if "created_at" not in step_columns:
            conn.execute("ALTER TABLE job_steps ADD COLUMN created_at TEXT NOT NULL DEFAULT ''")


def row_to_dict(row: sqlite3.Row | None) -> dict[str, Any] | None:
    return dict(row) if row is not None else None


def query_one(sql: str, params: tuple[Any, ...] = ()) -> dict[str, Any] | None:
    with transaction() as conn:
        row = conn.execute(sql, params).fetchone()
        return dict(row) if row is not None else None


def query_all(sql: str, params: tuple[Any, ...] = ()) -> list[dict[str, Any]]:
    with transaction() as conn:
        rows = conn.execute(sql, params).fetchall()
        return [dict(row) for row in rows]


def execute(sql: str, params: tuple[Any, ...] = ()) -> str:
    with transaction() as conn:
        cursor = conn.execute(sql, params)
        return str(cursor.lastrowid or "")


def log_job(job_type: str, job_id: str, message: str, level: str = "info") -> None:
    with transaction() as conn:
        conn.execute(
            "INSERT INTO job_logs(job_type, job_id, level, message, created_at) VALUES(?,?,?,?,?)",
            (job_type, job_id, level, message[:4000], utc_now()),
        )


def add_artifact(
    job_type: str,
    job_id: str,
    kind: str,
    path: str,
    label: str = "",
    step_key: str = "",
    metadata: dict[str, Any] | None = None,
) -> None:
    with transaction() as conn:
        conn.execute(
            """INSERT INTO artifacts(id, job_type, job_id, step_key, kind, label, path, metadata, created_at)
               VALUES(?,?,?,?,?,?,?,?,?)""",
            (
                __import__("app.util", fromlist=["new_id"]).new_id("art"),
                job_type,
                job_id,
                step_key,
                kind,
                label,
                str(path),
                json_dumps(metadata or {}),
                utc_now(),
            ),
        )
