---
name: illustration-styles
description: "Use when a process, system or business story should be drawn or animated: detailed ink line, isometric line in six colour schemes, pencil sketch or old engraving, with optional voiceover and music."
---

# Illustration styles

Illustrated stills and short animated videos that explain how a business or system works. Two decisions come first: the **style** (how it is drawn), then the **colour scheme**. A new colour scheme is not a new style.

## Choosing a style

Read `STYLES.md` first. It has the look, colours, rules and a picture of each style.

| Style | Suits |
|---|---|
| **Detailed ink** (default for business stories) | Process videos, trades, logistics, manufacturing, websites |
| **Isometric line** (default for technical systems) | Architecture, data flow, software. Six colour schemes |
| **Pencil sketch** | Early ideas and pitches |
| **Old engraving** | Premium, craft and heritage brands |

If a style is named, use it. If options are requested, draw the same scene in two to four styles. Do not fall back to flat, cartoony shapes.

## Workflow

1. **Story.** Name the audience, the 3 to 5 steps and the one object that travels through them (a parcel, a job sheet, a pallet). Use the real steps of the business. Never invent prices, savings, times or claims; ask or leave them out.
2. **Script.** One short spoken line per step, under about 11 words. Total 15 to 30 seconds for social.
3. **Format.** Vertical 1080x1920 for Reels and Stories, square 1080x1080 for feeds, landscape 1920x1080 for websites. Compose for the format; never just crop a landscape scene.
4. **Draw.** Start from the closest example. Get stills right before animating.
5. **Animate.** One pure function of time, `seek(t)`. See `references/animation.md`.
6. **Check.** Run `scripts/capture.py`, look at every frame, and fix overlaps, stray lines, clipped parts and wrong scale.
7. **Sound.** Optional voice and music. See `references/audio.md`.
8. **Export.** `scripts/film.py`, then `scripts/audio.py`.

## Commands

```bash
python3 scripts/capture.py examples/order-ink.html --times 2,5,8,13 --out sheet.png
python3 scripts/film.py examples/order-ink.html --out silent.mp4 --size 1360x800
python3 scripts/audio.py examples/order-script.json --video silent.mp4 --out final.mp4
```

## Final check

- The style is recognisable without its colours, and objects have believable proportions.
- One thing leads the eye at every moment.
- Text is readable at phone size, and the story works with the sound off.
- No real logos, brand characters or invented numbers.
- Any voice or font used for a client is licensed for commercial use.
- Work with no real client behind it is labelled a concept project.
