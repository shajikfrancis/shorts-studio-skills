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
