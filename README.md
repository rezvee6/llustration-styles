# illustration-styles

A Claude skill, with scripts, for illustrated business visuals and short animated videos: drawing styles, animation, voiceover and music.

- `SKILL.md`: what the skill does and the workflow
- `STYLES.md`: the style guide, with a picture of every style
- `references/`: animation rules, voice and music
- `examples/order-ink.html`: the parcel delivery animation, detailed ink
- `examples/order-ink.mp4`: the same, with voice and music
- `examples/styles.html`: the isometric, pencil and engraving styles, drawn from one shared scene
- `scripts/`: preview sheets, video export, audio

## Setup

Needs Python 3.10+ and ffmpeg.

```bash
./scripts/setup.sh
```

The draft voice (about 80 MB) downloads into `models/` and is not committed.

## Make the example video

```bash
python3 scripts/film.py examples/order-ink.html --out silent.mp4
python3 scripts/audio.py examples/order-script.json --video silent.mp4 --out final.mp4
```

## Use it as a skill

Clone or copy this folder to `~/.claude/skills/illustration-styles`.
