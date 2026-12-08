---
name: viral-find
description: Find the next YouTube Short idea for the Applied AI Guide channel. Use when the user wants video ideas, a topic, or "what should I make next". Takes a topic, niche, or episode history (defaults to applied AI, AI tools, short tech tutorials; riddles and puzzles on request), ranks three ideas, recommends one, and returns a Viral Brief.
---

# viral-find: find the next video idea

Stage 1 of Viral Shorts Studio (find, script, animate, voice, check). Works alone or feeds `viral-script`.

## Inputs (all optional)
- A topic, niche, or seed phrase.
- Episode history: titles or a list of past videos, to avoid repeats and keep the series coherent.
- `riddle` or `puzzle` to switch to riddle Shorts.
- An existing `viral-brief.md` (reuse its channel, style and history).

With no input, use the defaults: applied AI, AI tools, short tech tutorials, for the Applied AI Guide channel.

## Steps
1. Read the input. Note anything the history rules out.
2. If web search or fetch tools are available, do a quick current-research pass (recent releases, tool updates, questions people are asking). Open the pages you cite. If no such tool exists, or it fails, say so and continue with `research: none`.
3. Produce **three** ideas. For each:
   - **Title** (working)
   - **Hook** (first 3 seconds, one sentence)
   - **Viewer payoff** (what they can do or know after 30-45 s)
   - **Suggested visual** (what is on screen, kept simple enough to animate)
   - **Why now**: with live research, name the event and link the source. Without it, write "Editorial judgment: ..." and give the reasoning. Never invent view counts, search volumes, trend percentages, or dates.
   - **Sources**: links actually opened, or "none".
4. Rank them 1-3 with a score of 1-5 on each criterion, shown in a table: audience fit, timeliness, originality, explainability in a Short. State the total and one line of reasoning. Timeliness scores for ideas without sources are capped at 3 and labelled editorial.
5. Recommend one idea to produce next and say why in two sentences.
6. Return the **Viral Brief** for the recommended idea: topic, target audience, angle, suggested duration (30-45 s explainer; riddle = question + think time + reveal), source links, plus the hook, payoff, visual and working title. Set `stages_done: [find]`.

## Output
- The ranked table and three idea cards.
- The recommendation.
- A complete `viral-brief.md` (save it if you can write files).

## Example
Input: `/viral-find AI coding assistants, last videos: "5 ChatGPT prompts", "Cursor vs Copilot"`

Output (abridged):
```
| # | Idea | Fit | Timely | Original | Explainable | Total |
| 1 | Make your AI agent follow rules with one AGENTS.md file | 5 | 3* | 4 | 5 | 17 |
* editorial judgment, no live research available
Recommended: #1. Brief saved to viral-brief.md (stages_done: [find])
```
Riddle example: `/viral-find riddle` returns three riddles (each with answer and why the clues are fair), ranked the same way, and a brief with `format: riddle` and a filled `riddle:` block.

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
`topic, audience, angle, duration_sec, research, sources, format`, the `creative.hook/payoff/visual/title` fields, `riddle` (if any), and `stages_done`. You write no body section.
