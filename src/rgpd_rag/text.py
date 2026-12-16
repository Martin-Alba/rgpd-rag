"""Cleaning text that comes from users, models or MCP clients."""

from __future__ import annotations

import re

# Control characters except tab, newline and carriage return. Used as a validation pattern
# (`ALLOWED_TEXT`) and to clean text that comes from models or MCP clients (`clean_text`).
_CONTROL = r"\x00-\x08\x0B\x0C\x0E-\x1F\x7F"
ALLOWED_TEXT = rf"^[^{_CONTROL}]*$"
_CONTROL_RE = re.compile(f"[{_CONTROL}]")


def clean_text(text: str) -> str:
    """Removes control characters (PostgreSQL rejects NUL in text)."""
    return _CONTROL_RE.sub("", text)
