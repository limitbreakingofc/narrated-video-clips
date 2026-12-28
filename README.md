# Narrated Video Clips

An Agent Skill that turns a finished script into one narrated film made of
short generated clips: slice the script into chunks of about 10 seconds of
narration, generate at most 6 clips per request with a shared continuity
card (characters, narrator voice, style), stitch them with ffmpeg concat,
verify duration, and deliver a single file. Longer scripts continue part
by part in later requests.

## Install

Copy the `narrated-video-clips/` folder into your agent skills directory,
or install from this repository with your platform's skill installer, for
example:

```
npx skills add <owner>/narrated-video-clips
```

## Contents

- `SKILL.md` — the skill itself (workflow and rules).
- `references/stitching.md` — ffmpeg concat recipe and verification.
- `references/production-gates.md` — approval gates, proof before
  render, scene sheet, cost/assets, voice-first mix, viewer checks.
- `references/characters-and-voice.md` — character and narrator
  sheets, continuity card, reference material, scene-by-scene
  coherence check, honest limits of generated identity.
- `references/style-and-beats.md` — measured style sheet, 2–3 second
  beats with expression and camera, word-level sync, cheap draft,
  critique rounds, capturing corrections into the project.
- `references/story-cast-archive.md` — per-story cast archive in the
  story's own repository: sheets, approved reference stills, voice,
  settings, load-before-generating rule, approved versioned changes,
  and the public-repository privacy warning.
- `scripts/slice_script.py` — slice a script into 10-second narration
  chunks (Python 3, stdlib only).
- `tests/` — unit tests for the slicer.

## License

MIT. See [LICENSE](LICENSE).
