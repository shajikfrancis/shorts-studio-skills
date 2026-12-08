---
name: viral-script
description: Write an original English YouTube Short script (30-45 seconds) for Applied AI Guide as a timestamped table of voiceover, on-screen text and visual cues. Use when the user has a viral-find brief or a topic and wants the script. Handles explainers, demos and riddles (thinking time, hint, reveal).
---

# viral-script: write the Short

Stage 2 of Viral Shorts Studio. Accepts a `viral-find` brief **or** a bare topic.

## Inputs
- A Viral Brief (preferred), or a topic / sentence describing the video. If only a topic is given, build a minimal brief first and list your assumptions.
- Optional: duration (default 30-45 s; pick about 40), tone, riddle request.

## Rules
- Original English only. Do not copy phrasing from sources; paraphrase and cite in the brief.
- **Hook in the first 3 seconds** (row 1 ends at 0:03). It must promise something the video then delivers.
- **Payoff before the call to action.** The demo, insight or answer is fully delivered first.
- **Closing CTA**, natural, last 3-4 seconds, default: "Like this Short and subscribe to Applied AI Guide for more." Use `creative.cta` if set.
- Facts: state only what you can support. Anything uncertain gets a `[verify]` marker in the notes, not in the voiceover.
- Timing: voiceover must fit its row. Use 2.5 words per second as the budget (about 150 wpm); a row may hold at most `seconds x 2.5` words, rounded down, and the total should land within the target duration. Count the words, do not guess. `scripts/check_timing.py` does this for a saved script (optional; counting by hand is fine).

## Output
1. **Script table**:

| Time | Voiceover | On-screen text | Visual cue |
|---|---|---|---|
| 0:00-0:03 | ... | ... | ... |

2. **Timing check**: words per row, budget per row, total words, estimated runtime, and any rows over budget with the fix applied.
3. **Notes**: assumptions, claims to verify, alternative hook.
4. Updated Viral Brief with a `## Script` section holding the table; `stages_done` gains `script`; downstream `animate`, `voice`, `check` go in `stale` if they were already done.

### Riddle Shorts
Set `format: riddle` and fill `riddle:`. Structure: hook (the riddle is read once, clearly), optional replay of the key clue, **thinking time** (default 5 s; row is on-screen countdown, voiceover silent or a light line), optional **hint** (one sentence, does not give the answer), **answer reveal** that explains the reasoning clue by clue, then the CTA. The working title and on-screen text before the reveal must not state the answer. Check the clues point to one answer.

## Example
Input: `/viral-script` with the AGENTS.md brief.

```
| 0:00-0:03 | Your AI agent keeps ignoring your rules. Here's the fix. | STOP REPEATING YOURSELF | Robot facepalms next to a chat window |
| 0:03-0:12 | Put your rules in one file called AGENTS dot M D, in your project root. | AGENTS.md | File appears in a folder tree |
...
| 0:36-0:40 | Like this Short and subscribe to Applied AI Guide for more. | Applied AI Guide | End card, like + subscribe icons |
Timing: 98 words / 40 s = 2.45 wps. OK.
```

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
The `## Script` section, `riddle` block (when you write the riddle itself), `duration_sec` if you adjust it, and `stages_done`.
