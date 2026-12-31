#!/usr/bin/env python3
"""Validate all SKILL.md files have YAML frontmatter (name + description) and no private data."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md"))
FORBIDDEN = re.compile(
    r"(192\.168\.[0-9]+\.[0-9]+|C:\\Users\\|/home/[^/]+/|@gmail\.com|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})"
)

errors = []
if not SKILLS:
    errors.append("No SKILL.md files found.")

for path in SKILLS:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n") or "\nname:" not in text or "\ndescription:" not in text:
        errors.append(f"{path}: missing valid YAML frontmatter (name/description)")
    m = FORBIDDEN.search(text)
    if m:
        errors.append(f"{path}: forbidden private pattern detected: {m.group(0)}")

if errors:
    for e in errors:
        print("ERROR:", e, file=sys.stderr)
    raise SystemExit(1)

print(f"OK: validated {len(SKILLS)} SKILL.md files with zero privacy issues.")
