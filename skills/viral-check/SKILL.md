---
name: viral-check
description: Pre-publish review of a YouTube Short from whatever material exists (brief, script, storyboard, narration, captions, rendered video). Checks hook, facts, pacing, readability, audio and caption alignment, asset rights, payoff, title and thumbnail match, and the Applied AI Guide end card. Returns Ready, Needs edits, or Blocked with prioritized fixes.
---

# viral-check: review before publishing

Stage 5 of Viral Shorts Studio. Review what exists and say precisely what could not be checked.

## Inputs
Any subset of: brief, script, storyboard, narration/captions, rendered video, title, thumbnail description.

## Checks
| # | Check | Needs |
|---|---|---|
| 1 | Opening hook lands within 3 s and makes a promise | script (video to confirm) |
| 2 | Factual claims: list each, mark supported / needs source / wrong; do not assert unverified facts | script + sources |
| 3 | Pacing: words per row vs 2.5 wps, total vs target 30-45 s, scene change cadence | script / storyboard; final audio for real values |
| 4 | Visual readability: contrast, text size, safe zones (top ~150 px, bottom ~380 px, right ~120 px), one idea per scene | storyboard; render for real frames |
| 5 | Audio and caption alignment | captions + final audio; estimates only otherwise |
| 6 | Asset rights: every asset original, generated, or licensed with source; no unlicensed music, logos, footage, voices | asset list |
| 7 | Payoff: the demo/insight/answer promised in the hook is delivered, **before** the call to action | script |
| 8 | Title and thumbnail match the video and are not misleading | title/thumbnail text |
| 9 | Riddles: clues support exactly one answer, thinking time present, hint does not leak, title and thumbnail keep the reveal a surprise | riddle block |
| 10 | End card shows "Applied AI Guide" with like and subscribe icons, and the CTA follows the payoff | storyboard; render for confirmation |

If a rendered video exists, inspect it (duration, resolution 1080x1920, audio present, sampled frames) with `ffprobe`/`ffmpeg` or a vision-capable view, and report what you actually measured.

## Verdict
- **Ready**: all checks that can be run pass; remaining unchecked items are listed and are only those needing a final render or asset the user has not made yet.
- **Needs edits**: fixable problems exist (weak hook, overrun, missing source, missing end-card text, unclear rights).
- **Blocked**: a problem prevents publishing - the payoff is not delivered, a false or unsupported claim central to the video, riddle answer ambiguous or leaked, unlicensed asset, no "Applied AI Guide" CTA at all.

## Output
1. **Verdict** in one line.
2. **Check table**: each check as Pass / Fix / Blocked / Not checkable (state which material is missing).
3. **Prioritized fixes** (P0 blockers, P1 should fix, P2 polish), each with timestamp or scene, the problem, and a concrete replacement.
4. **Not yet verifiable**: items that require a final render, final audio, or missing asset.
5. Updated brief: `## Check` section with the verdict and date; `stages_done` gains `check`. Do not edit other sections; propose fixes instead.

## Example
`/viral-check` on a brief + script + storyboard returns: "Needs edits. P1 0:36-0:40: end card text missing 'Applied AI Guide'. P1 total 112 words in 40 s = 2.8 wps, trim row 4. Not checkable: audio/caption sync, frame readability (no render)."

<!-- viral-brief:begin -->
## Viral Brief v1 (shared hand-off format)

Every stage reads and writes one Markdown file, `viral-brief.md`, in the working folder (or a pasted copy of it). It is YAML frontmatter plus one section per stage.

```markdown
---
viral_brief: 1
channel: Applied AI Guide
format: explainer          # explainer | tutorial | riddle
topic: ""
audience: ""
angle: ""
duration_sec: 40           # target; 30-45 default
research: none             # live = sources fetched this run; none = editorial judgment only
sources: []                # [{title, url, note}] - real links only, never invented
creative:
  hook: ""
  payoff: ""
  visual: ""
  title: ""                # working title; for riddles it must not reveal the answer
  style: applied-ai-guide  # deep navy, cream text, yellow + mint accents, optional one-eyed robot
  mascot: true
  cta: "Like this Short and subscribe to Applied AI Guide for more."
riddle:                    # only when format: riddle
  question: ""
  answer: ""
  reasoning: ""
  hint: ""
  think_sec: 5
stages_done: []            # any of: find, script, animate, voice, check
stale: []                  # stages whose output is out of date after an upstream edit
---

## Script
## Storyboard
## Narration
## Check
```

Rules for every stage:
1. Read what is present. Fill missing fields with the stated defaults and list them under "Assumptions"; ask the user only when a missing value would change the result (for example, no topic at all).
2. Write only your own section and the frontmatter fields you own. Never delete another stage's section.
3. Append your stage to `stages_done`. If you changed a field that earlier output depends on (topic, duration, answer, script text), add the downstream stages to `stale`.
4. `sources` holds only links you actually opened or that the user supplied. `research: none` means no trend or statistics claims.
5. A brief pasted into chat works the same as a file. Return the updated brief in full at the end of your answer, and save it if you can write files.
<!-- viral-brief:end -->

## You own
The `## Check` section and `stages_done`. Fix suggestions go in the report, not into other stages' sections.
