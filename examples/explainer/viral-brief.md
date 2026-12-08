---
viral_brief: 1
channel: Applied AI Guide
format: explainer
topic: "Give your AI coding assistant standing rules with one AGENTS.md file"
audience: "Developers and hobbyists already using an AI coding assistant (Cursor, Copilot, Claude Code, etc.) who are tired of repeating the same instructions every session"
angle: "Stop re-explaining your project to your AI: write the rules once in a plain Markdown file in the repo root and the assistant reads them every time."
duration_sec: 41
research: none
sources: []
creative:
  hook: "Your AI coding assistant forgets your project rules every single chat - here's the one file that fixes that."
  payoff: "Viewer can create a short AGENTS.md (build/test commands, code style, do/don't list) and put it in their repo so the assistant follows it by default."
  visual: "Split screen: left, a chat where the user retypes the same rules and the robot looks tired; right, a file named AGENTS.md with 3-4 short bullet rules, then the robot nodding and a green check on generated code. Simple text cards, no real UI needed."
  title: "Stop Repeating Yourself to Your AI Coder"
  style: applied-ai-guide
  mascot: true
  cta: "Like this Short and subscribe to Applied AI Guide for more."
stages_done: [find, script, animate, voice, check]
stale: []
---

## Assumptions
- Channel, style, mascot and CTA use Applied AI Guide defaults.
- Duration 40 s (default range 30-45 s).
- Past videos ("5 ChatGPT prompts", "Cursor vs Copilot") are excluded; this idea is about a tool-agnostic workflow, not a tool comparison or prompt list.
- No web research was done. Before scripting, verify which assistants support AGENTS.md and which use their own file names (e.g. Cursor rules, CLAUDE.md, Copilot instructions). Do not state tool support as fact until checked.

## Ranked ideas

| # | Idea | Fit | Timely | Original | Explainable | Total |
|---|------|-----|--------|----------|-------------|-------|
| 1 | One AGENTS.md file so your AI coder follows your rules | 5 | 3* | 4 | 5 | 17 |
| 2 | Ask your AI to write the test first, then the code | 4 | 3* | 4 | 4 | 15 |
| 3 | Why your AI coder breaks big tasks (and how to split them) | 4 | 3* | 3 | 4 | 14 |

\* Editorial judgment, no live research; timeliness capped at 3.

### 1. Stop Repeating Yourself to Your AI Coder
- **Hook:** Your AI coding assistant forgets your project rules every single chat.
- **Payoff:** Write a short AGENTS.md (commands, style, do/don't) and get consistent output.
- **Visual:** Retyped rules vs. one file in the repo root; robot nods.
- **Why now:** Editorial judgment: repo-level instruction files are becoming a common convention across coding assistants, and it complements the earlier tool-comparison video without repeating it.
- **Sources:** none

### 2. Test First, Then Code
- **Hook:** Want AI code that actually works? Make it write the test first.
- **Payoff:** A three-step prompt pattern: describe behavior, generate failing test, then generate code to pass it.
- **Visual:** Red failing test turns green as code appears; robot holds a checklist.
- **Why now:** Editorial judgment: users commonly complain about plausible-looking but broken AI code; a test-first habit is a concrete fix.
- **Sources:** none

### 3. Split the Task
- **Hook:** Your AI coder isn't dumb, you gave it too big a job.
- **Payoff:** Break a request into small, checkable steps and review each one.
- **Visual:** One giant block shatters into labelled step cards with check marks.
- **Why now:** Editorial judgment: evergreen pain point for anyone attempting multi-file changes with an assistant.
- **Sources:** none

## Reasoning
#1 wins on explainability and fit: one file, one concept, easy to show in 40 s, with an immediate action for the viewer. #2 and #3 are good backups for the series.

## Recommendation
Produce #1. It gives viewers a concrete 2-minute action, is clearly different from both past videos, and is simple to animate with text cards and the robot.

## Script

| Time | Voiceover | On-screen text | Visual cue |
|---|---|---|---|
| 0:00-0:03 | AI forgets rules? One file fixes it. | STOP REPEATING YOURSELF | Tired one-eyed robot beside a chat window |
| 0:03-0:10 | Every chat, you retype the same rules: how to test, how to format, what never to touch. | Same rules. Every. Chat. | Left split: user retypes a rules list, copy-paste loop, robot slumps |
| 0:10-0:18 | Instead, create a Markdown file named AGENTS dot M D in your project's root folder. | AGENTS.md | Right split: folder tree, AGENTS.md appears at the root |
| 0:18-0:30 | Keep it short. List your build and test commands. Add your code style. Then write a few do's and don'ts. Like: run tests before finishing. Never edit generated files. | Commands / Style / Do + Don't | File opens, 3-4 bullet rules type in one by one, matching labels highlight |
| 0:30-0:36 | Some tools read it automatically; others use their own filename. Check your docs. | Check your tool's filename | Robot nods, green check on generated code, small "docs" icon |
| 0:36-0:41 | Like this Short and subscribe to Applied AI Guide for more. | Applied AI Guide | End card, like + subscribe icons, robot waves |

## Timing check

| Row | Words | Budget (sec x 2.5) | Status |
|---|---|---|---|
| 0:00-0:03 | 7 | 7 | OK |
| 0:03-0:10 | 17 | 17 | OK |
| 0:10-0:18 | 15 | 20 | OK |
| 0:18-0:30 | 29 | 30 | OK |
| 0:30-0:36 | 13 | 15 | OK |
| 0:36-0:41 | 11 | 12 | OK |

Total 92 words / 41 s = 2.24 wps (about 37 s of speech at 2.5 wps). OK. The CTA first fit a 4 s row at 11 words against a budget of 10, so I widened the last row to 5 s and moved duration to 41 s.

## Script notes
- Assumptions: kept the brief's tone and mascot; no tool names are stated, because the brief says tool support is unchecked.
- [verify] Which assistants read AGENTS.md automatically and which use their own filenames. The voiceover only says "some tools... others use their own filename", so check this before publishing, then optionally name tools.
- [verify] The on-screen "Commands / Style / Do + Don't" are suggestions, not a spec.
- Alternative hook: "You've typed these same rules into your AI a hundred times. Stop."

## Storyboard

**Format:** 1080x1920, 9:16, 30 fps. Style: Applied AI Guide (navy #0B1B3A, cream #FFF4DC text, yellow #FFD23F + mint #5CE0B8 accents, bold rounded sans such as Poppins ExtraBold, key text >= 64 px). Mascot on (one-eyed mint robot).
**Safe zone:** nothing important above y=150, below y=1540 (380 px bottom), or right of x=960 (120 px right). Captions in y 1050-1450.
**Timing:** script rows kept; long rows are split into scenes so a change lands every 3-5 s (split noted in "Time").

| # | Time | Shot description | Animation direction | Transition | On-screen text / caption | Asset prompt |
|---|---|---|---|---|---|---|
| 1 | 0:00-0:03 (script row 1) | Tired robot slumped beside a chat window full of repeated messages; one bubble flashes yellow. | Chat bubbles pop in with 0.2 s overshoot; headline slams in on the first beat; robot eye droops. | Whip pan right | STOP REPEATING YOURSELF (cream, 96 px, y~1150) | Flat vector mint one-eyed robot, drooping, beside a chat window with stacked blank bubbles, deep navy background, cream and yellow accents, centered in upper-middle, 9:16, no text in image. |
| 2 | 0:03-0:06 (row 2, part 1) | Left half: user chat input where the same rules list is typed again; copy-paste icon loops. | Rules lines type in, then a looping copy-paste arrow; counter "x1, x2, x3" ticks up. | Quick cut | Same rules. Every. Chat. (words land one per beat, y~1100) | Flat vector chat window with a three-line placeholder rules list and a circular copy-paste arrow, navy background, cream lines, yellow arrow, 9:16, no text in image. |
| 3 | 0:06-0:10 (row 2, part 2) | Robot slumps lower, eye half-closed; three rule chips (test / format / never touch) sink past it. | Chips drop and bounce with ease-out; robot sags over 0.4 s. | Push down | Test? Format? Never touch? (chips labelled in edit) | Flat vector mint robot slumped, three empty rounded rectangle chips falling beside it, navy background, yellow accents, 9:16, no text in image. |
| 4 | 0:10-0:14 (row 3, part 1) | Right split takes over: simple folder tree (project root). | Folder tree draws in line by line; screen wipes from left split to right. | Wipe left-to-right | Project root (small label) | Flat vector folder tree with 4 generic folders and files on navy, cream outlines, mint highlight on the root, 9:16, no text in image. |
| 5 | 0:14-0:18 (row 3, part 2) | AGENTS.md file icon appears at the root with a mint glow; robot looks at it curious. | File drops in with 0.2 s overshoot and glow pulse; robot eye widens. | Zoom in on file | AGENTS.md (cream, 110 px, y~1150) | Flat vector Markdown file icon with a mint glow inside a folder tree, curious mint one-eyed robot at the side, navy background, 9:16, no text in image. |
| 6 | 0:18-0:24 (row 4, part 1) | File opens as a document card; labels "Commands" and "Style" highlight as lines type in. | Lines type one by one; matching label highlights yellow in sync with narration. | Cut | Commands / Style (labels, y~1100-1300) | Flat vector open document card with three empty bullet lines and two highlighted tab labels, navy background, cream card, yellow highlights, 9:16, no text in image. |
| 7 | 0:24-0:30 (row 4, part 2) | Same card scrolls to Do / Don't lists; a green check and a red cross appear beside two rules. | Do line gets mint check, Don't line gets a red-pink cross, each popping with overshoot. | Slide up | Do + Don't. Run tests. Never edit generated files. | Flat vector document card with two lines, one with a mint check mark and one with a crossed circle, navy background, 9:16, no text in image. |
| 8 | 0:30-0:36 (row 5) | Robot nods with a thumbs-up; generated code block shows a green check; small docs icon appears at the corner (inside the safe zone). | Robot nod loop; check draws in; docs icon pops in at 0:33. | Whip pan right | Check your tool's filename | Flat vector happy mint one-eyed robot giving a thumbs up beside a code block with a mint check and a small book icon, navy background, 9:16, no text in image. |
| 9 | 0:36-0:41 (row 6, **end card**) | Centered brand card with channel name, thumbs-up and bell/subscribe icons, robot waving. | Title scales in 0.3 s; thumbs-up (yellow) pops, then bell (mint) rings; robot waves on loop. | Scale up from scene 8 | Applied AI Guide (cream, 120 px, center); icons below | Flat vector yellow thumbs-up icon, mint bell icon, friendly mint one-eyed robot waving, navy background, centered composition within safe area, 9:16, no text in image. |

End card note: script row 6 is 5 s (CTA voiceover, 11 words). The end card runs the full 5 s; if you want the 3-4 s version, shorten the row in the script.

### Asset list
| Asset | Origin | Rights status |
|---|---|---|
| Mint one-eyed robot (poses: tired, curious, thumbs-up, wave) | Original / generated for this channel | Own / generated |
| Chat window, folder tree, document card, check/cross icons | Original vector or generated | Own / generated |
| Thumbs-up and bell/subscribe icons | Drawn in-house (no YouTube logos) | Own |
| Fonts (Poppins ExtraBold or Montserrat Black) | Open fonts, SIL OFL | Licensed: confirm licence file when downloading |
| Music / SFX | Not chosen yet | Unknown: flag, pick a licensed or royalty-free track and record source and licence |

### Video generation prompt
9:16 vertical, 41 seconds, flat vector animation in a deep navy (#0B1B3A) world with cream (#FFF4DC), yellow (#FFD23F) and mint (#5CE0B8) accents and a friendly mint one-eyed robot mascot built from simple geometric shapes. 0:00-0:03 the tired robot sits beside a chat window of piling bubbles; 0:03-0:10 the same rules list is retyped in a loop and the robot slumps; 0:10-0:18 a folder tree appears and a Markdown file icon drops into the root with a glow as the robot looks curious; 0:18-0:30 the file opens as a document card, bullet lines appear one by one with highlighted labels, then a mint check and a crossed circle land beside two rules; 0:30-0:36 the robot nods and gives a thumbs-up beside a code block with a green check, with a small docs icon; 0:36-0:41 a centered end card with a yellow thumbs-up, a mint bell and the robot waving. Quick ease-out motion, 0.2-0.4 s transitions, scene change every 3-5 s, keep key visuals out of the top 150 px, bottom 380 px and right 120 px. Do not render any text inside the model (text overlays are added in post), no real logos, no real people's likeness.

### Notes
- No render performed; this is a plan and prompt only.
- Script is unchanged. Optional note for `script`: row 6 is 5 s versus the 3-4 s end card guidance.
- Assumption: no text appears in generated assets, so all labels (AGENTS.md, rules, Applied AI Guide) are added in the edit.

## Narration

**Status: ESTIMATED TIMINGS (no audio yet; must be re-synced to the final recording).**
**Voice direction:** warm, friendly, slightly fast (about 2.7 words/s, hook a touch faster). Smile in the voice; no announcer tone. Voice must be licensed or the user's own; no cloning of a real person without documented consent.

### Clean narration (CAPS = emphasis, `[0.3s]` = pause)
```
# 0:00-0:03  budget 7 words
AI FORGETS rules? [0.3s] ONE file fixes it.
# 0:03-0:10  budget 17 words
Every chat, you retype the SAME rules: [0.3s] how to test, how to format, [0.2s] what NEVER to touch.
# 0:10-0:18  budget 20 words
Instead, create a Markdown file named AGENTS dot M D [0.2s] in your project's ROOT folder.
# 0:18-0:30  budget 30 words
Keep it SHORT. [0.3s] List your build and test commands. Add your code style. [0.2s] Then write a few DO's and DON'Ts. [0.3s] Like: run tests before finishing. Never edit generated files.
# 0:30-0:36  budget 15 words
Some tools read it automatically; [0.2s] others use their own filename. [0.3s] Check your DOCS.
# 0:36-0:41  budget 12 words
Like this Short and subscribe to Applied AI Guide for more.
```

### Pacing notes
- Target about 2.7 wps overall (slightly fast); 92 words is about 34 s of speech in a 41 s video, leaving about 3 s for the pauses above and about 4 s of breathing room.
- Breathe at the `[0.3s]` marks; row 4 is the densest (29 words in 12 s): keep the list items punchy and do not rush the final "Never edit generated files."
- Row 6 gets 5 s for 11 words: relax and smile; end on "more" and hold the last beat for the robot wave.
- Per-row budget at 2.5 wps: 7, 17, 20, 30, 15, 12 words (rows use 7, 15, 29, 13, 11 and 17; see timing check above).

### Pronunciation guide
| Term | Say it as | Hint |
|---|---|---|
| AGENTS.md | "AGENTS dot M D" (AY-jents dot EM DEE) | Spelled in the script; say each letter of M D |
| Markdown | "MARK-down" | Plain English word |
| AI | "A-I" (AY EYE) | Letters |
| Applied AI Guide | "a-PLIED A-I guide" | Channel name, say the same every time |
| build / test / style | plain English | no special handling |
| generated | "JEN-er-ay-ted" | plain English |

No unsure brand pronunciations in this script (no tool names are spoken). Optional SSML: `<say-as interpret-as="characters">AI</say-as>`, `AGENTS dot <say-as interpret-as="characters">MD</say-as>`.

### Caption table (ESTIMATED TIMINGS; re-sync after recording)
| # | Start | End | Caption (max 2 lines x 32 chars) |
|---|---|---|---|
| 1 | 0:00.000 | 0:02.950 | AI forgets rules? / One file fixes it. |
| 2 | 0:03.000 | 0:05.832 | Every chat, you retype / the same rules: |
| 3 | 0:05.882 | 0:08.303 | how to test, how to format, |
| 4 | 0:08.353 | 0:09.950 | what never to touch. |
| 5 | 0:10.000 | 0:12.617 | Instead, create a Markdown file |
| 6 | 0:12.667 | 0:15.283 | named AGENTS.md (highlight) |
| 7 | 0:15.333 | 0:17.950 | in your project's root folder. |
| 8 | 0:18.000 | 0:19.191 | Keep it short. |
| 9 | 0:19.241 | 0:21.674 | List your build and / test commands. |
| 10 | 0:21.724 | 0:23.329 | Add your code style. |
| 11 | 0:23.379 | 0:26.226 | Then write a few / do's and don'ts. |
| 12 | 0:26.276 | 0:28.295 | Like: run tests / before finishing. |
| 13 | 0:28.345 | 0:29.950 | Never edit generated files. |
| 14 | 0:30.000 | 0:32.258 | Some tools read it / automatically; |
| 15 | 0:32.308 | 0:34.566 | others use their own filename. |
| 16 | 0:34.616 | 0:35.950 | Check your docs. |
| 17 | 0:36.000 | 0:38.223 | Like this Short and subscribe |
| 18 | 0:38.273 | 0:40.950 | to Applied AI Guide for more. |

SRT file: `captions.srt` (ESTIMATED TIMINGS). Captions sit in the safe zone y 1050-1450. Caption 6 shows "AGENTS.md" on screen while the voice says "AGENTS dot M D". Caption 8 is 1.2 s for 3 words (about 2.5 wps): fine.

### Audio
No TTS tool available; no audio generated. Record the narration above or use an external licensed TTS, then re-run `/viral-voice` with the audio file to get SYNCED captions and a per-row duration check.

### Suggested script edits (not applied)
- Row 6 is 5 s versus a 3-4 s end card; shorten if you want a tighter finish.

## Check

**Verdict: Needs edits** (2026-12-08). Checked from text only: brief, script, storyboard, narration, estimated captions. No render, no final audio, no thumbnail.

| # | Check | Result |
|---|---|---|
| 1 | Hook | Fix: spoken hook "AI forgets rules? One file fixes it." is vague; brief hook is stronger |
| 2 | Facts | Fix: no sources (research: none); tool-support line unverified |
| 3 | Pacing | Pass (est.): about 91 words / 41 s = 2.2 wps; real values need final audio |
| 4 | Readability | Fix: 96 px headline too wide for one line; render needed to confirm |
| 5 | Audio/caption | Not checkable: no final audio; SRT is estimated |
| 6 | Asset rights | Fix: music/SFX unchosen, font licence unconfirmed |
| 7 | Payoff | Pass: delivered 0:10-0:30, before CTA at 0:36 |
| 8 | Title/thumbnail | Pass for title; thumbnail not checkable (none described) |
| 9 | Riddle | N/A (explainer) |
| 10 | End card | Pass on plan (Applied AI Guide, like + subscribe icons, CTA after payoff); render needed |

P1: hook wording; verify AGENTS.md support claim or soften; headline wrap; music/font licence. P2: row 6 is 5 s vs 3-4 s card; scene 7 starts 0:24 but "do's and don'ts" is spoken about 0:23.4.
