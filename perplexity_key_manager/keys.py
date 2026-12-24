"""Validation and safe handling for a user's OWN official Perplexity API key.

This module never generates, fabricates, or guesses API keys. A real key can
only be issued by Perplexity itself (https://console.perplexity.ai).
"""
from __future__ import annotations

import os
import re
from pathlib import Path

# Official keys are shown by Perplexity with a ``pplx-`` prefix. This is a
# *plausibility* check only: passing it does NOT prove a key is real, active,
# or funded. Only Perplexity's API can confirm that (see ``client.test_connection``).
_KEY_RE = re.compile(r"^pplx-[A-Za-z0-9_\-]{16,}$")

ENV_VAR = "PERPLEXITY_API_KEY"
OFFICIAL_CONSOLE_URL = "https://console.perplexity.ai"
OFFICIAL_DOCS_URL = "https://docs.perplexity.ai"


def validate_key_format(key: str | None) -> tuple[bool, str]:
    """Return (ok, reason). Format check only -- never proof of validity."""
    if key is None or not str(key).strip():
        return False, "no key provided"
    key = str(key).strip()
    if any(ch.isspace() for ch in key):
        return False, "key contains whitespace (check for copy/paste errors)"
    if not key.startswith("pplx-"):
        return False, "key does not start with the official 'pplx-' prefix"
    if not _KEY_RE.match(key):
        return False, "key is too short or contains unexpected characters"
    return True, "format looks plausible (only Perplexity can confirm it is real)"


def mask_key(key: str | None) -> str:
    """Mask a key for display: keep prefix + last 4 chars, hide the rest."""
    if not key:
        return "(none)"
    key = str(key).strip()
    if len(key) <= 12:
        return "pplx-••••" if key.startswith("pplx-") else "••••"
    return f"{key[:5]}••••••••{key[-4:]}"


def load_key_from_env(env: dict | None = None) -> str | None:
    env = os.environ if env is None else env
    value = env.get(ENV_VAR, "").strip()
    return value or None


def load_key_from_dotenv(path: str | Path = ".env") -> str | None:
    """Read PERPLEXITY_API_KEY from a local .env file (never writes one).

    Keep .env out of git (it is in .gitignore) and prefer your OS secret
    manager / host environment variables in production.
    """
    p = Path(path)
    if not p.is_file():
        return None
    for raw in p.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, _, value = line.partition("=")
        if name.strip() == ENV_VAR:
            return value.strip().strip('"').strip("'") or None
    return None


def load_key(env: dict | None = None, dotenv_path: str | Path = ".env") -> str | None:
    """Environment variable first, then local .env. Returns None if absent."""
    return load_key_from_env(env) or load_key_from_dotenv(dotenv_path)
