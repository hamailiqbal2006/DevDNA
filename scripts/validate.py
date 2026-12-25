#!/usr/bin/env python3
"""Offline, dependency-free documentation and manifest validator."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []
manifest = json.loads((ROOT / "MANIFEST.json").read_text(encoding="utf-8"))
for target in manifest["entrypoints"] + manifest["modules"]:
    if not (ROOT / target).is_file():
        errors.append(f"Missing manifest path: {target}")
for md in ROOT.rglob("*.md"):
    text = md.read_text(encoding="utf-8")
    for dest in re.findall(r"\]\(([^)]+)\)", text):
        if dest.startswith(("https://", "http://", "#", "mailto:")):
            continue
        local = dest.split("#", 1)[0]
        if local and not (md.parent / local).exists():
            errors.append(f"Broken relative link {md.relative_to(ROOT)} -> {dest}")
    if re.search(r"(?i)(sk-[A-Za-z0-9]{40,}|ghp_[A-Za-z0-9]{25,})", text):
        errors.append(f"Potential credential in {md.relative_to(ROOT)}")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"DevDNA validated: {len(list(ROOT.rglob('*.md')))} Markdown files; manifest, links and simple secret patterns OK")
