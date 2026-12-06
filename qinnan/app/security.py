from __future__ import annotations

import base64
import hashlib
import os

from cryptography.fernet import Fernet, InvalidToken

from .config import SECRET_FILE


def _load_or_create_key() -> bytes:
    env_key = os.environ.get("QINNAN_SECRET_KEY", "").strip()
    if env_key:
        if len(env_key) >= 32:
            digest = hashlib.sha256(env_key.encode("utf-8")).digest()
            return base64.urlsafe_b64encode(digest)
        return env_key.encode("utf-8")
    if SECRET_FILE.exists():
        return SECRET_FILE.read_bytes().strip()
    key = Fernet.generate_key()
    SECRET_FILE.write_bytes(key)
    try:
        os.chmod(SECRET_FILE, 0o600)
    except OSError:
        pass
    return key


_FERNET = Fernet(_load_or_create_key())


def encrypt_secret(plaintext: str | None) -> str | None:
    if not plaintext:
        return None
    return _FERNET.encrypt(plaintext.encode("utf-8")).decode("ascii")


def decrypt_secret(token: str | None) -> str | None:
    if not token:
        return None
    try:
        return _FERNET.decrypt(token.encode("ascii")).decode("utf-8")
    except InvalidToken:
        return None


def mask_secret(value: str | None) -> str:
    if not value:
        return ""
    if len(value) <= 8:
        return "••••••••"
    return f"{value[:3]}…{value[-2:]}"
