#!/usr/bin/env python3
"""Validate the Viral Shorts Studio skill pack.

Checks: five skills exist; frontmatter parses and has valid name/description
(name == folder, lowercase-hyphen, <=64 chars; description non-empty, <=1024);
required sections; shared brief block identical to canonical; README mentions
every skill; helper scripts compile.
"""
import pathlib
import py_compile
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ["viral-find", "viral-script", "viral-animate", "viral-voice", "viral-check"]
BEGIN, END = "<!-- viral-brief:begin -->", "<!-- viral-brief:end -->"
errors = []


def err(msg):
    errors.append(msg)
    print("FAIL", msg)


def ok(msg):
    print("ok  ", msg)


canon = (ROOT / "shared" / "viral-brief-format.md").read_text(encoding="utf-8").strip()
for name in SKILLS:
    p = ROOT / "skills" / name / "SKILL.md"
    if not p.exists():
        err(f"{name}: SKILL.md missing")
        continue
    text = p.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        err(f"{name}: no frontmatter")
        continue
    try:
        fm = yaml.safe_load(m[1])
    except yaml.YAMLError as e:
        err(f"{name}: frontmatter YAML error {e}")
        continue
    if not isinstance(fm, dict) or set(fm) != {"name", "description"}:
        err(f"{name}: frontmatter keys must be exactly name, description (got {sorted(fm or {})})")
        continue
    if fm["name"] != name or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", fm["name"]) or len(fm["name"]) > 64:
        err(f"{name}: bad name {fm['name']!r}")
    if not isinstance(fm["description"], str) or not 20 <= len(fm["description"]) <= 1024:
        err(f"{name}: description length {len(str(fm['description']))} out of range")
    for heading in ("## Inputs", "## Output", "## Example"):
        if heading not in text:
            err(f"{name}: missing section {heading}")
    if "{{BRIEF}}" in text:
        err(f"{name}: unreplaced {{{{BRIEF}}}}")
    b = re.search(re.escape(BEGIN) + r"\n(.*?)\n" + re.escape(END), text, re.S)
    if not b:
        err(f"{name}: brief block markers missing")
    elif b[1].strip() != canon:
        err(f"{name}: brief block differs from shared/viral-brief-format.md (run tools/sync_brief.py)")
    if "You own" not in text:
        err(f"{name}: missing 'You own' ownership note")
    if not any(e.startswith(name) for e in errors):
        ok(f"{name}: frontmatter, sections, brief block")

readme = (ROOT / "README.md").read_text(encoding="utf-8") if (ROOT / "README.md").exists() else ""
for name in SKILLS:
    if f"/{name}" not in readme or f"${name}" not in readme:
        err(f"README missing /{name} or ${name}")
for script in ROOT.glob("**/scripts/*.py"):
    try:
        py_compile.compile(str(script), doraise=True)
        ok(f"compiles {script.relative_to(ROOT)}")
    except py_compile.PyCompileError as e:
        err(f"{script}: {e}")

print(f"\n{'PASS' if not errors else 'FAIL'}: {len(errors)} problem(s)")
sys.exit(1 if errors else 0)
