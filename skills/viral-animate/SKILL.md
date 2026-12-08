---
name: viral-animate
description: Turn a YouTube Short script into a 9:16 scene-by-scene visual plan in the Applied AI Guide style (deep navy, cream text, yellow and mint accents, optional friendly one-eyed robot), with shot descriptions, animation, transitions, asset prompts, an end card, and a ready-to-use video generation prompt. Renders only when asked and a render tool exists.
---

# viral-animate: script to visual plan

Stage 3 of Viral Shorts Studio. Accepts a script (a `viral-script` table, a brief containing `## Script`, or pasted text) and an optional style reference (image, description, or brand notes).

## Inputs
- Script with timestamps. If the script has no timestamps, split it using 2.5 words per second and say the timings are estimated.
- Optional style reference. If absent, use the default **Applied AI Guide** style below.
- Optional: "render it" (see Rendering).

## Default style: Applied AI Guide
- Canvas 1080x1920, 9:16, 30 fps.
- Background deep navy (`#0B1B3A`), main text bold cream (`#FFF4DC`), accents yellow (`#FFD23F`) and mint (`#5CE0B8`).
- Bold rounded sans-serif for headlines (for example Poppins ExtraBold or Montserrat Black); cream on navy, minimum 64 px for key text.
- Optional mascot: a friendly one-eyed robot, simple geometric shapes, mint body, one large round eye. Include it when `creative.mascot` is true. It reacts to the content (curious, surprised, thumbs-up).
- Motion: quick, clean, ease-out; 0.2-0.4 s transitions; one idea per scene; a scene change at least every 3-5 s.

## Safe zones (Shorts interface)
Keep captions and key visuals inside the safe area: leave about 150 px at the top, about 380 px at the bottom (title, channel name, buttons), and about 120 px on the right side (action buttons). Captions sit in the vertical middle-lower third, roughly y 1050-1450. State the zone in the storyboard header and place nothing important outside it.

## Output
1. **Storyboard table**, one row per scene:

| # | Time | Shot description | Animation direction | Transition | On-screen text / caption | Asset prompt |
|---|---|---|---|---|---|---|

   Scene times must match the script rows (or be merged/split with a note). Asset prompts are self-contained image or animation prompts (subject, style palette, composition, aspect 9:16, "no text in image" when text is added in the edit).
2. **End card** scene, last 3-4 s: "Applied AI Guide" in large cream text, like and subscribe icons (thumbs-up in yellow, bell or subscribe button in mint) animated in, mascot waving if enabled. It comes after the payoff, with the CTA voiceover.
3. **Asset list**: every asset, whether it is original/generated, and its rights status (own, generated, licensed: source and licence required; unknown = flag).
4. **Video generation prompt**: one paragraph a text-to-video tool can use, 9:16, total duration, palette, scene sequence with timestamps, no text rendering inside the model (text overlays are added in post), no real logos or real people's likeness.
5. Updated brief: `## Storyboard` section, `stages_done` gains `animate`.

## Rendering (only on request)
Do not render unless the user asks. If asked: check which tools actually exist (a video-generation tool, or `ffmpeg` for a basic render from stills and text). If none, say so, deliver the plan and prompt, and stop. If one exists, use it, then verify the file (path, duration, resolution via `ffprobe`) and report the **actual** output path and measured values. Never describe a render that did not happen. Generated media must not copy another creator's work.

## Example
`/viral-animate` on the AGENTS.md script produces 8 scenes; scene 1 (0:00-0:03): "Robot at laptop, chat bubbles piling up, one flashes red. Animation: bubbles pop in with 0.2 s overshoot, text slams in on beat. Transition: whip pan right." Scene 8 is the Applied AI Guide end card.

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
The `## Storyboard` section and `stages_done`. Do not edit the script; if timings need to change, propose the change in a note and mark `script` for review.
