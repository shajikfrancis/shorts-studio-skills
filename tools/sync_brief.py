#!/usr/bin/env python3
"""Insert/refresh the shared Viral Brief block in every SKILL.md.

Canonical text: shared/viral-brief-format.md. Each skill embeds it between
markers so skills stay self-contained when installed on their own.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BEGIN, END = "<!-- viral-brief:begin -->", "<!-- viral-brief:end -->"


def block() -> str:
    text = (ROOT / "shared" / "viral-brief-format.md").read_text(encoding="utf-8").strip()
    return f"{BEGIN}\n{text}\n{END}"


def main() -> int:
    new = block()
    for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
        s = skill.read_text(encoding="utf-8")
        if BEGIN in s:
            s2 = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda m: new, s, flags=re.S)
        elif "{{BRIEF}}" in s:
            s2 = s.replace("{{BRIEF}}", new)
        else:
            print(f"!! no placeholder or markers in {skill}")
            return 1
        if s2 != s:
            skill.write_text(s2, encoding="utf-8", newline="\n")
            print(f"updated {skill.parent.name}")
        else:
            print(f"unchanged {skill.parent.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
