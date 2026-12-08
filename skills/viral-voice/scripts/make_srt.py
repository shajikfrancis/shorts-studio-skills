#!/usr/bin/env python3
"""Build an ESTIMATED SRT from a viral-script table (no audio needed).

Usage: python make_srt.py script.md out.srt [--max-chars 32]
Each row's voiceover is split into captions of <=2 lines x max-chars, spread across
the row's time slot in proportion to word count. Timings are estimates until synced
to real audio.
"""
import argparse
import re
import sys

ROW = re.compile(r"^\|\s*(\d+:\d{2})\s*[-–—]\s*(\d+:\d{2})\s*\|\s*(.*?)\s*\|")


def script_lines(path):
    """Rows of the first timestamped table inside '## Script' (or the whole file if none)."""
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


def secs(t):
    m, s = t.split(":")
    return int(m) * 60 + int(s)


def ts(x):
    ms = round(x * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def chunks(words, limit):
    out, cur = [], []
    for w in words:
        if cur and len(" ".join(cur + [w])) > limit * 2 - 2:
            out.append(cur)
            cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    return out


def two_lines(ws, limit):
    text = " ".join(ws)
    if len(text) <= limit:
        return text
    best, mid = None, len(text) / 2
    for i in range(1, len(ws)):
        a, b = " ".join(ws[:i]), " ".join(ws[i:])
        if best is None or abs(len(a) - mid) < abs(len(best[0]) - mid):
            best = (a, b)
    return f"{best[0]}\n{best[1]}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("out")
    ap.add_argument("--max-chars", type=int, default=32)
    a = ap.parse_args()
    n, lines = 0, []
    for line in script_lines(a.script):
        m = ROW.match(line)
        if not m or not m[3] or m[3].startswith("("):
            continue
        start, end = secs(m[1]), secs(m[2])
        words = m[3].split()
        groups = chunks(words, a.max_chars)
        total = len(words)
        t = float(start)
        for g in groups:
            d = (end - start) * len(g) / total
            n += 1
            lines.append(f"{n}\n{ts(t)} --> {ts(t + d - 0.05)}\n{two_lines(g, a.max_chars)}\n")
            t += d
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    print(f"wrote {n} captions to {a.out} (ESTIMATED TIMINGS)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
