#!/usr/bin/env python3
"""Check that voiceover in a viral-script table fits its time slots.

Usage: python check_timing.py script.md [--wps 2.5] [--min 30] [--max 45]
Reads Markdown table rows: | 0:00-0:03 | voiceover | on-screen | visual |
Exit code 0 = all rows fit, 1 = problems.
"""
import argparse
import re
import sys

ROW = re.compile(r"^\|\s*(\d+:\d{2})\s*[-–—]\s*(\d+:\d{2})\s*\|\s*(.*?)\s*\|")


def script_lines(path):
    """Lines of the '## Script' section if the file has one, else the whole file.

    Only the first timestamped table is used so storyboard/narration tables in a
    full viral-brief.md are not double counted.
    """
    lines = open(path, encoding="utf-8").read().splitlines()
    heads = [i for i, l in enumerate(lines) if re.match(r"^##\s+Script\b", l)]
    if heads:
        end = next((j for j in range(heads[0] + 1, len(lines)) if lines[j].startswith("## ")), len(lines))
        lines = lines[heads[0] + 1:end]
    out, seen = [], False
    for l in lines:
        if ROW.match(l):
            seen = True
            out.append(l)
        elif seen and not l.startswith("|"):
            break
    return out


def secs(t: str) -> int:
    m, s = t.split(":")
    return int(m) * 60 + int(s)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--wps", type=float, default=2.5)
    ap.add_argument("--min", type=int, default=30)
    ap.add_argument("--max", type=int, default=45)
    a = ap.parse_args()

    rows, bad = [], False
    for line in script_lines(a.file):
        m = ROW.match(line)
        if m:
            start, end, vo = secs(m[1]), secs(m[2]), m[3]
            words = len(re.findall(r"[\w'’.-]+", vo)) if vo and not vo.startswith("(") else 0
            rows.append((m[1], m[2], end - start, words))
    if not rows:
        print("No script rows found.")
        return 1
    print(f"{'Time':<12}{'Sec':>4}{'Words':>7}{'Budget':>8}  Status")
    for s, e, d, w in rows:
        budget = int(d * a.wps)
        ok = w <= budget
        bad |= not ok
        print(f"{s}-{e:<6}{d:>4}{w:>7}{budget:>8}  {'ok' if ok else 'OVER'}")
    total = rows[-1][1]
    dur = secs(total) - secs(rows[0][0])
    words = sum(r[3] for r in rows)
    print(f"Total: {words} words, {dur}s slots, {words / dur:.2f} wps (budget {a.wps})")
    if rows[0][2] > 3 and secs(rows[0][1]) - secs(rows[0][0]) > 3:
        print("Warning: first row is longer than 3 s; hook should land within 3 s.")
        bad = True
    if not a.min <= dur <= a.max:
        print(f"Warning: duration {dur}s outside {a.min}-{a.max}s.")
        bad = True
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
