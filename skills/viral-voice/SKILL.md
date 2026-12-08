---
name: viral-voice
description: Prepare narration and captions for a YouTube Short from its script - clean narration text, pacing, pauses, emphasis, pronunciation guidance for technical terms, caption text, and SRT captions (estimated unless final audio exists). Generates audio only on request with a licensed or authorized voice, and reports the real duration.
---

# viral-voice: narration and captions

Stage 4 of Viral Shorts Studio. Accepts a script (`viral-script` table, a brief with `## Script`, or pasted text) and optional voice, tone, or pronunciation preferences.

## Inputs
- Script. Use only the voiceover column.
- Optional: voice (e.g. warm, upbeat, calm teacher), pace, tone, pronunciation overrides, an existing audio file (WAV/MP3/M4A).

## Output
1. **Clean narration script**: the voiceover only, one line per script row, with timestamps as comments. Remove stage directions. Spell out symbols and file names as spoken ("AGENTS dot M D").
2. **Pacing notes**: target pace (about 150 wpm for tutorials, a touch faster for hooks), where to breathe, per-row duration budget at 2.5 words per second.
3. **Pauses and emphasis**: mark pauses as `[0.3s]`, emphasised words in CAPS or `*word*`. Riddles: silence or a light line for the thinking time, a beat before the reveal.
4. **Pronunciation guide**: a table of technical terms (AI, GPT, LLM, API, JSON, GitHub, `.md`, `npm`, Claude, Codex, etc.) with a plain respelling (e.g. "A-P-I", "JAY-son") and an SSML/phoneme hint when useful. Use the user's preferences over defaults. Do not guess brand pronunciations you are unsure of; flag them.
5. **Caption text**: two lines max, about 32 characters per line, 2-3 words per second of reading pace, captions inside the Shorts safe zone, key terms may be highlighted. Provide as a table and as an **SRT file**.
   - **No final audio**: every timing is an **estimate** from word counts. Label the SRT and the table "ESTIMATED TIMINGS" and say they must be re-synced.
   - **Final audio provided**: get real word timings with a transcription/alignment tool if one exists (for example a local Whisper, or the `transcribe_audio` tool of an installed plugin); build the SRT from them; label "SYNCED". If no tool exists, keep estimates and say so. `scripts/make_srt.py` builds an estimated SRT from a script table.
6. **Audio (only on request)**: if the user asks and a text-to-speech tool exists, generate with a voice that is licensed or that the user is authorized to use. Do not clone or imitate a real person's voice without their documented consent. Then measure the real duration (`ffprobe`), report the actual file path and duration, compare with the script and each row, and **flag scenes that need timing adjustment** (rows where narration runs over or under by more than about 0.3 s). If no TTS tool exists, say so and deliver the narration pack for recording or an external tool.
7. Updated brief: `## Narration` section (narration, pronunciation table, caption table, status ESTIMATED or SYNCED, audio path and duration if any); `stages_done` gains `voice`.

## Example
`/viral-voice warm, friendly, slightly fast` on the AGENTS.md script returns narration with `[0.3s]` pauses, a pronunciation table (`AGENTS.md` -> "AGENTS dot M D"), an `.srt` marked ESTIMATED TIMINGS (0:00:00,000 --> 0:00:02,800 ...), and the line "No TTS tool available; no audio generated."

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
The `## Narration` section, any `.srt`/audio files you create, and `stages_done`. Do not rewrite the script; suggest edits and flag timing overruns.
