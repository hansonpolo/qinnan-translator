from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import zipfile
from pathlib import Path


RULES = [
    ("private_key", re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("fernet_or_encrypted_secret", re.compile(rb"gAAAA[A-Za-z0-9_=\-]{20,}")),
    ("likely_api_key", re.compile(rb"\bsk-(?!test-|mock-)[A-Za-z0-9_\-]{16,}")),
    ("bearer_token", re.compile(rb"(?i)bearer\s+[A-Za-z0-9_\-.=]{16,}")),
    ("provider_endpoint", re.compile(
        rb"(?i)https?://[^\s\x00\"'<>]*(?:aliyuncs\.com|api\.openai\.com|api\.anthropic\.com|api\.moonshot\.cn|open\.bigmodel\.cn)[^\s\x00\"'<>]*"
    )),
]
FORBIDDEN_NAMES = {".env", "secret.key", "qinnan.db", "qinnan.db-wal", "qinnan.db-shm"}


def candidate_files(root: Path) -> list[Path]:
    if (root / ".git").is_dir() and shutil.which("git"):
        result = subprocess.run(
            ["git", "-C", str(root), "ls-files", "--cached", "--others", "--exclude-standard"],
            check=True, capture_output=True, text=True, encoding="utf-8",
        )
        return [root / line for line in result.stdout.splitlines() if line.strip()]
    return [path for path in root.rglob("*") if path.is_file() and ".git" not in path.parts and ".venv" not in path.parts]


def scan_bytes(data: bytes, relative: str, findings: list[dict[str, str]]) -> None:
    for rule, pattern in RULES:
        if pattern.search(data):
            findings.append({"path": relative, "rule": rule})


def main() -> None:
    parser = argparse.ArgumentParser(description="Fail when a GitHub-bound tree contains likely API secrets or oversized files.")
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    root = args.root.resolve()
    findings: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []
    files = candidate_files(root)
    for path in files:
        relative = path.relative_to(root).as_posix()
        name = path.name
        if name in FORBIDDEN_NAMES or (name.startswith(".env") and name != ".env.example"):
            findings.append({"path": relative, "rule": "runtime_or_environment_file"})
            continue
        size = path.stat().st_size
        if size > 100 * 1024 * 1024:
            findings.append({"path": relative, "rule": "github_100_mib_limit"})
            continue
        if size > 50 * 1024 * 1024:
            warnings.append({"path": relative, "rule": "github_50_mib_warning"})
        if zipfile.is_zipfile(path):
            try:
                with zipfile.ZipFile(path) as archive:
                    for info in archive.infolist():
                        if info.is_dir() or info.file_size > 100 * 1024 * 1024:
                            continue
                        scan_bytes(archive.read(info), f"{relative}!/{info.filename}", findings)
            except (OSError, zipfile.BadZipFile):
                findings.append({"path": relative, "rule": "unreadable_archive"})
            continue
        try:
            scan_bytes(path.read_bytes(), relative, findings)
        except OSError:
            findings.append({"path": relative, "rule": "unreadable_file"})

    report = {
        "root": str(root),
        "files_scanned": len(files),
        "status": "failed" if findings else "passed",
        "findings": findings,
        "warnings": warnings,
        "note": "This is a high-confidence secret scan, not proof that every possible secret is absent. Rotate any key that was ever committed.",
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    raise SystemExit(1 if findings else 0)


if __name__ == "__main__":
    main()
