from __future__ import annotations

import json
import threading
from typing import Any

from .db import transaction
from .util import utc_now


_ACTIVE: dict[str, threading.Thread] = {}
_LOCK = threading.Lock()


def is_active(key: str) -> bool:
    thread = _ACTIVE.get(key)
    return bool(thread and thread.is_alive())


def _submit(key: str, target, *args, **kwargs) -> bool:
    with _LOCK:
        existing = _ACTIVE.get(key)
        if existing and existing.is_alive():
            return False
        thread = threading.Thread(target=_thread_wrapper, args=(key, target, args, kwargs), daemon=True)
        _ACTIVE[key] = thread
        thread.start()
        return True


def _thread_wrapper(key: str, target, args: tuple[Any, ...], kwargs: dict[str, Any]) -> None:
    try:
        target(*args, **kwargs)
    except Exception:
        # State and traceback are persisted by the underlying runner/service.
        pass
    finally:
        with _LOCK:
            current = _ACTIVE.get(key)
            if current is threading.current_thread():
                _ACTIVE.pop(key, None)


def start_file_parse(file_id: str) -> bool:
    def run() -> None:
        from .parsers.service import process_file

        try:
            process_file(file_id)
        except Exception:
            pass

    return _submit(f"file-parse-{file_id}", run)


def start_ocr(file_id: str, page_ranges: list[list[int]] | None = None, only_missing: bool = True) -> bool:
    def run() -> None:
        from .parsers.service import ocr_file_pages

        def progress(done: int, total: int, message: str) -> None:
            with transaction() as conn:
                row = conn.execute("SELECT metadata FROM files WHERE id=?", (file_id,)).fetchone()
                metadata = {}
                if row and row["metadata"]:
                    try:
                        metadata = json.loads(row["metadata"])
                    except json.JSONDecodeError:
                        metadata = {}
                metadata["ocr_progress"] = {"done": done, "total": total, "message": message, "updated_at": utc_now()}
                conn.execute(
                    "UPDATE files SET metadata=?, status='ocr_running', updated_at=? WHERE id=?",
                    (json.dumps(metadata, ensure_ascii=False), utc_now(), file_id),
                )

        try:
            with transaction() as conn:
                conn.execute("UPDATE files SET status='ocr_running', error='', updated_at=? WHERE id=?", (utc_now(), file_id))
            ocr_file_pages(file_id, page_ranges, only_missing=only_missing, progress_callback=progress)
        except Exception as exc:
            with transaction() as conn:
                conn.execute(
                    "UPDATE files SET status='needs_ocr', error=?, updated_at=? WHERE id=?",
                    (str(exc)[:2000], utc_now(), file_id),
                )

    return _submit(f"file-ocr-{file_id}", run)


def start_training(job_id: str) -> bool:
    def run() -> None:
        from .training.runner import run_pipeline

        try:
            run_pipeline(job_id)
        except Exception:
            pass

    return _submit(f"training-{job_id}", run)


def start_final_test(job_id: str, case_limit: int | None = None) -> bool:
    def run() -> None:
        from .training.runner import freeze_and_run_final_test

        try:
            freeze_and_run_final_test(job_id, case_limit=case_limit)
        except Exception:
            pass

    return _submit(f"final-{job_id}", run)


def start_translation(job_id: str) -> bool:
    def run() -> None:
        from .translation.runner import run_translation_job

        try:
            run_translation_job(job_id)
        except Exception:
            pass

    return _submit(f"translation-{job_id}", run)
