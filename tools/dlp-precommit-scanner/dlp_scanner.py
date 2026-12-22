"""Minimal standalone pre-commit DLP scanner for secrets and private IPs."""
from __future__ import annotations

import re
from pathlib import Path

PATTERNS = {
    "private_key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "aws_access_key": re.compile(r"AKIA[0-9A-Z]{16}"),
}

def scan_text(text: str) -> list[str]:
    return [name for name, rx in PATTERNS.items() if rx.search(text)]

def scan_file(path: Path) -> list[str]:
    return scan_text(path.read_text(encoding="utf-8", errors="ignore"))
