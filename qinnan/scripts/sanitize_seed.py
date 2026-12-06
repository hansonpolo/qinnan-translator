from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
from pathlib import Path


KEEP_TABLES = {"packs", "rules", "exemplars"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a secret-free first-run seed database.")
    parser.add_argument("source", type=Path, help="Local runtime qinnan.db; never uploaded")
    parser.add_argument("output", type=Path, help="Destination qinnan.seed.db")
    args = parser.parse_args()
    source_path = args.source.resolve()
    output_path = args.output.resolve()
    if source_path == output_path:
        raise SystemExit("Refusing to overwrite the source database.")
    if output_path.exists():
        raise SystemExit(f"Output already exists; choose a new path: {output_path}")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    source = sqlite3.connect(f"file:{source_path.as_posix()}?mode=ro", uri=True)
    try:
        sensitive_values = [
            row[0].encode("utf-8")
            for row in source.execute(
                "SELECT base_url FROM model_configs WHERE base_url<>'' "
                "UNION SELECT api_key_encrypted FROM model_configs WHERE api_key_encrypted IS NOT NULL AND api_key_encrypted<>''"
            )
            if row[0]
        ]
        target = sqlite3.connect(output_path)
        try:
            source.backup(target)
            tables = [row[0] for row in target.execute("SELECT name FROM sqlite_master WHERE type='table'")]
            for table in tables:
                if table.startswith("sqlite_"):
                    continue
                if table not in KEEP_TABLES:
                    target.execute(f'DELETE FROM "{table}"')
            target.execute("DELETE FROM sqlite_sequence")
            target.execute("UPDATE packs SET root_path='data/style_packs/' || id")
            target.commit()
            target.execute("PRAGMA journal_mode=DELETE")
            target.execute("VACUUM")
            target.execute("PRAGMA optimize")
            integrity = target.execute("PRAGMA integrity_check").fetchone()[0]
            if integrity != "ok":
                raise RuntimeError(f"Seed integrity check failed: {integrity}")
            counts = {
                table: target.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()[0]
                for table in ("packs", "rules", "exemplars", "model_configs", "model_calls", "files", "training_jobs", "translation_jobs")
            }
            if any(counts[name] for name in ("model_configs", "model_calls", "files", "training_jobs", "translation_jobs")):
                raise RuntimeError(f"Seed was not emptied correctly: {counts}")
        finally:
            target.close()
    finally:
        source.close()

    raw = output_path.read_bytes()
    leaked = sum(1 for value in sensitive_values if value and value in raw)
    if leaked:
        output_path.unlink(missing_ok=True)
        raise RuntimeError("Sensitive values remained in the seed; output deleted.")
    report = {
        "format": "qinnan-first-run-seed-v1",
        "contains": ["packs", "rules", "exemplars"],
        "excluded": [
            "API base URLs and encrypted API keys", "model call requests and responses",
            "uploaded documents", "training history", "translation history", "logs and exports",
        ],
        "counts": counts,
        "sha256": sha256(output_path),
        "bytes": output_path.stat().st_size,
        "sqlite_integrity_check": "ok",
        "sensitive_value_scan": "passed",
    }
    report_path = output_path.with_suffix(".json")
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
