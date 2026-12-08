# What was tested (2026-12-08)

## Tested and passed
| Item | How | Result |
|---|---|---|
| Skill files | `python tools/validate.py` | 5/5 pass: frontmatter parses, `name` equals folder, description length, required sections, identical shared-brief block, README lists every skill in both syntaxes, helper scripts compile |
| Claude Code, full workflow, **explainer** (AGENTS.md rules-file Short) | Real headless runs, `claude -p "/viral-find ..."` then `/viral-script`, `/viral-animate`, `/viral-voice`, `/viral-check`, one call per stage, skills installed at project scope, state passed only through `viral-brief.md` | All five stages ran; brief ended with `stages_done: [find, script, animate, voice, check]`; verdict "Needs edits" (vague hook, unconfirmed tool-support claim, no music/font rights, no render) |
| Claude Code, full workflow, **riddle** (three mislabeled boxes) | Same, starting with `/viral-find riddle: ...` | All five stages ran; riddle block (question, answer, reasoning) carried through; reveal not leaked before 0:20; verdict "Needs edits" |
| Start at any stage | `/viral-script` ran from a brief with no manual input; the first untidy attempt also ran three stages from one prompt | Works from the shared brief |
| Helper scripts | `check_timing.py`, `make_srt.py` run on both generated scripts | Word counts match the agents' own counts (92 and 75 words). Found and fixed a bug: they double-counted rows from the storyboard and narration tables in a full brief |
| Installer | `tools/install.py --agent claude` and `--agent codex` into scratch projects | Files land in `.claude/skills/` and `.agents/skills/` |

Outputs are in `examples/explainer` and `examples/riddle`.

## Not tested
- **Codex.** No Codex CLI is installed here, so `$viral-find` etc. were never run. The syntax and folder locations come from OpenAI's docs (`$skill` mention, `/skills` picker, `.agents/skills`, `~/.agents/skills`). A community report says `~/.agents/skills` was not discovered in some new Codex desktop sessions; if that happens use project scope.
- **User-scope install** (`~/.claude/skills`, `~/.agents/skills`) was not run, to avoid changing your home folder.
- **Live research.** Runs used "no web research", so the `research: live` path and source links were not exercised.
- **Media generation.** No video render and no text-to-speech audio were produced: no render or TTS tool was available, and none was requested. `ffmpeg`/`ffprobe` exist locally but the render and duration-measuring paths were not run. Every SRT is an ESTIMATE; synced SRT from real audio was not tested.
- **Helper scripts inside headless runs:** the agents asked to run them but headless mode had no shell approval, so they counted by hand (the skills allow this). The scripts were run separately by me.
- **Content quality caveats:** the riddle's reveal row (0:26-0:32) reads awkwardly in the generated script; the check stage did not flag it.
