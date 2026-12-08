#!/usr/bin/env python3
"""Copy the five viral-* skills into an agent's skills folder.

  python tools/install.py --agent claude|codex|both [--scope user|project] [--project DIR] [--dest DIR]

Locations (per official docs):
  Claude Code  user: ~/.claude/skills/<name>/    project: <project>/.claude/skills/<name>/
  Codex        user: ~/.agents/skills/<name>/    project: <project>/.agents/skills/<name>/
--dest overrides the parent skills folder (used for testing).
"""
import argparse
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent


def targets(agent, scope, project):
    base = pathlib.Path.home() if scope == "user" else pathlib.Path(project).resolve()
    out = []
    if agent in ("claude", "both"):
        out.append(base / ".claude" / "skills")
    if agent in ("codex", "both"):
        out.append(base / ".agents" / "skills")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--agent", choices=["claude", "codex", "both"], default="both")
    ap.add_argument("--scope", choices=["user", "project"], default="user")
    ap.add_argument("--project", default=".")
    ap.add_argument("--dest")
    a = ap.parse_args()
    dests = [pathlib.Path(a.dest)] if a.dest else targets(a.agent, a.scope, a.project)
    for dest in dests:
        for skill in sorted((ROOT / "skills").iterdir()):
            if skill.is_dir():
                shutil.copytree(skill, dest / skill.name, dirs_exist_ok=True,
                                ignore=shutil.ignore_patterns("__pycache__"))
        print(f"installed 5 skills to {dest}")


if __name__ == "__main__":
    main()
