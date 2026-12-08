# Viral Shorts Studio

A reusable skill pack for the **Applied AI Guide** YouTube channel. Five skills that each work alone and hand their output to the next stage through one shared brief file.

| Stage | Skill | What it does |
|---|---|---|
| 1 | `viral-find` | Three ranked Short ideas, one recommendation, and a brief |
| 2 | `viral-script` | 30-45 s timestamped script (voiceover, on-screen text, visual cues); riddle mode |
| 3 | `viral-animate` | 9:16 storyboard, asset prompts, end card, video-generation prompt |
| 4 | `viral-voice` | Narration, pacing, pronunciation, captions and SRT |
| 5 | `viral-check` | Pre-publish review: Ready / Needs edits / Blocked |

## Quick start

### Claude Code

1. Get the repo and install the skills for all your projects:
   ```powershell
   git clone https://github.com/shajikfrancis/shorts-studio-skills.git
   cd shorts-studio-skills
   python tools/install.py --agent claude --scope user
   ```
   (No Python? Copy the five folders from `skills/` into `~/.claude/skills/` by hand.)
2. Start a new Claude Code session (or restart it). Type `/` and you should see `viral-find`, `viral-script`, `viral-animate`, `viral-voice`, `viral-check`.
3. In a project or episode folder, run:
   ```text
   /viral-find AI coding assistants
   ```
   Then `/viral-script`, `/viral-animate`, `/viral-voice`, `/viral-check`. Each stage reads and updates `viral-brief.md` in that folder.

### Codex (CLI or IDE)

1. Get the repo and install:
   ```powershell
   git clone https://github.com/shajikfrancis/shorts-studio-skills.git
   cd shorts-studio-skills
   python tools/install.py --agent codex --scope user
   ```
   (Or copy the five folders from `skills/` into `~/.agents/skills/`.) To use the skills in one repository only, run `python tools/install.py --agent codex --scope project --project <path-to-your-project>`.
2. Restart Codex. Run `/skills` or type `$` to confirm the five skills are listed.
3. In your episode folder, run:
   ```text
   $viral-find AI coding assistants
   ```
   Then `$viral-script`, `$viral-animate`, `$viral-voice`, `$viral-check`.

Codex uses `$name` to call a skill, not `/name`. In both agents you can also describe the task in plain words ("write the script for this brief") and the matching skill is picked from its description.

## Install options

Python 3 is needed only for the installer and the optional helper scripts. To install for both agents at once:

```powershell
python tools/install.py --agent both --scope user
```

This copies the five folders in `skills/` to:

| Agent | User scope (all projects) | Project scope (`--scope project --project DIR`) |
|---|---|---|
| Claude Code | `~/.claude/skills/<name>/SKILL.md` | `<project>/.claude/skills/<name>/SKILL.md` |
| Codex | `~/.agents/skills/<name>/SKILL.md` | `<project>/.agents/skills/<name>/SKILL.md` |

Or copy the folders by hand. Use `--agent claude` or `--agent codex` for one agent. Restart the agent if a new skill does not show up.

## Invoke

Syntax checked against the official docs ([Claude Code skills](https://code.claude.com/docs/en/skills), [Codex skills](https://developers.openai.com/codex/skills)):

| | Claude Code | Codex (CLI / IDE) |
|---|---|---|
| Explicit call | `/viral-find` | `$viral-find` |
| Browse skills | type `/` | type `$`, or run `/skills` |
| With input | `/viral-find riddles about logic` | `$viral-find riddles about logic` |
| Automatic | yes, from the skill description | yes, from the skill description |

Codex does not register skills as `/viral-find`; use `$viral-find` there. In both agents you can also just describe the task ("write the script for this brief") and the matching skill is picked from its description. If a skill is installed through a plugin in Claude Code the command is namespaced (`/plugin:skill`); the manual install above is not.

## The shared brief

All stages read and write `viral-brief.md` (format in [shared/viral-brief-format.md](shared/viral-brief-format.md), also embedded in each `SKILL.md` so any skill works installed alone). It carries topic, audience, angle, duration, sources, hook, payoff, visual, title, riddle data, style and CTA, plus a section per stage and `stages_done` / `stale` markers. A stage edits only its own section; if you change something upstream, downstream stages are marked `stale`.

## Run the full workflow

```text
/viral-find                                  -> viral-brief.md (topic, angle, sources)
/viral-script                                -> adds ## Script
/viral-animate                               -> adds ## Storyboard + video prompt
/viral-voice warm, friendly, slightly fast   -> adds ## Narration + SRT
/viral-check                                 -> adds ## Check with a verdict
```

In Codex replace `/` with `$`:

```text
$viral-find   $viral-script   $viral-animate   $viral-voice   $viral-check
```

Each stage uses `viral-brief.md` in the working folder; say "use ./episodes/ep12/viral-brief.md" to point elsewhere.

## Start at any stage

- **Have a topic only:** `/viral-script How to give an AI agent project rules with AGENTS.md`. The skill builds a minimal brief and lists its assumptions.
- **Have a script:** paste it and run `/viral-animate` or `/viral-voice`. A script without timestamps gets estimated timings, labelled as such.
- **Have a finished edit:** run `/viral-check` with whatever exists (script, captions, video file, title). It reports which checks could not run.
- **Riddles:** `/viral-find riddle` (or `/viral-script` with a riddle). The brief gets `format: riddle` and a `riddle:` block (question, answer, reasoning, hint, thinking time).
- **Own style:** `/viral-animate style: <description or image path>` overrides the default Applied AI Guide look (deep navy, cream text, yellow and mint accents, optional one-eyed robot).

## Media generation (optional, never assumed)

- `viral-animate` renders only if you ask **and** a render tool exists (a video generator, or `ffmpeg` for a basic render). It reports the real file and its measured duration; otherwise it hands you the plan and a generation prompt.
- `viral-voice` generates audio only if you ask **and** a TTS tool exists, with a licensed or authorized voice. Without final audio, SRT timings are labelled ESTIMATED.
- `viral-check` marks anything needing a final render or asset as "not checkable".

## Helpers and validation

```powershell
python tools/validate.py                                   # validate all five skills
python tools/sync_brief.py                                 # re-embed shared brief after editing it
python skills/viral-script/scripts/check_timing.py script.md
python skills/viral-voice/scripts/make_srt.py script.md out.srt
```

See [TESTING.md](TESTING.md) for what was actually tested.

## License

Copyright (c) 2026 shajikfrancis. All rights reserved. This is not open-source software: you may not copy, modify or redistribute it without written permission. See [LICENSE](LICENSE).
