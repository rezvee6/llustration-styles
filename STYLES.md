# Style guide

Four styles. Choose the **style** first, then the **colour scheme** if it has any.

| Style | Colours | Use it for |
|---|---|---|
| [1. Detailed ink](#1-detailed-ink) | Black on white | Business videos, process stories, trades, logistics, manufacturing |
| [2. Isometric line](#2-isometric-line) | Six schemes | Systems, data flow, software, technical explainers |
| [3. Pencil sketch](#3-pencil-sketch) | Graphite with blue | Early ideas, pitches, a personal feel |
| [4. Old engraving](#4-old-engraving) | Black and red on cream | Premium, craft and heritage brands |

If no style is named: detailed ink for a business story, isometric Night blueprint for a technical system.

---

## 1. Detailed ink

| | |
|---|---|
| ![Phone on a desk](previews/detailed-ink-order.png) | ![Packing bench](previews/detailed-ink-pack.png) |
| ![Van on a street](previews/detailed-ink-deliver.png) | ![Front door](previews/detailed-ink-door.png) |

**Feel:** a realistic 2D line drawing, like good packaging or a magazine illustration. Clean, never cartoony. Code: `examples/order-ink.html`.

- **Colour:** ink #111 on white. Grey #8a8a8a only for distant background.
- **Line weights:** outline 2.3, structural edges 1.3, detail 0.75, hatching 0.6. A single weight looks basic.
- **Proportions:** draw the real object with its real parts. A van has arches, door seams, a mirror, a sliding door, lamps and alloy wheels.
- **View:** front-on, with a short angled side on boxes and benches.
- **Shading:** fine hatching on the side away from the light. No gradients.
- **Materials:** wood grain, patches of brick, glass glints, tape and printed labels. Let brick patches fade out rather than fill the wall.
- **Solid black:** a few areas only, such as tyres, a door or an interior.
- **Grounding:** a hatched shadow under everything that stands on the floor.
- **Framing:** objects fill the frame. Use a wide world and a moving camera instead of shrinking everything into one view.

**Avoid:** bare outlines, clip-art shapes, floating objects, black everywhere.

---

## 2. Isometric line

**Feel:** a precise technical drawing seen from above at a fixed angle. Code: `examples/styles.html`.

| Night blueprint (default) | Classic cyanotype | Ink on paper |
|---|---|---|
| ![](previews/isometric-night-blueprint.png) | ![](previews/isometric-classic-cyanotype.png) | ![](previews/isometric-ink-on-paper.png) |
| **Mono, one accent** | **Solid shaded** | **X-ray wireframe** |
| ![](previews/isometric-mono-accent.png) | ![](previews/isometric-solid-shaded.png) | ![](previews/isometric-xray-wireframe.png) |

- **Projection:** `sx = ox + (x - y) * 0.866`, `sy = oy + (x + y) * 0.5 - z`. No perspective.
- **Boxes:** three faces, top lightest and right darkest. Paint back to front by `x + y`, then `z`.
- **Lines:** 0.9, or 1.3 to 1.5 for the lit part.
- **Focus:** one lit part. Everything else is quieter.
- **Labels and arrows:** short monospace labels, curved arrows that end on objects.
- **Process version:** previous and next buttons, a `5 / 6` counter, a one-sentence caption, current step lit and the rest dimmed.

| Scheme | Background | Line | Lit line | Faces: top, left, right | Lit faces: top, left, right | Labels |
|---|---|---|---|---|---|---|
| Night blueprint | #0b1416 | #3f6484 | #cfe6ff | #13232d #0f1c24 #0c171d | #35577a #26425f #1c334b | #86a9c6 |
| Classic cyanotype | #174a86 | #a9c8ea | #ffffff | #1d5495 #194d8b #164680 | #5b93d2 #437cbd #3069a9 | #dceaf9 |
| Ink on paper | #f6f3ea | #8593a3 | #16324f | #fffdf7 #f0ece0 #e6e1d3 | #c3d8ec #a5c2dd #8cafcf | #4b5b6b |
| Mono, one accent | #141414 | #6a6a6a | #ff9450 | #242424 #1c1c1c #171717 | #7a3d18 #5c2d11 #47220c | #a8a8a8 |
| Solid shaded | #e9eefb | #5b6cae | #8c3519 | #ffffff #b9c6f0 #94a5de | #ffc7ae #f0936c #d96f45 | #3d4b85 |
| X-ray wireframe | #07130f | #3d8a70 | #b4ffe2 | none, hidden edges dashed | none | #7fc4ab |

Night blueprint has sparse dots behind it. Cyanotype has a drafting grid in #2a5f9f.

---

## 3. Pencil sketch

![Pencil sketch](previews/pencil-sketch.png)

**Feel:** drawn by hand in a notebook, unfinished on purpose. Code: `pencil()` in `examples/styles.html`.

- **Colour:** paper #f7f4ec with fine grain, graphite `rgba(52,50,48,.62)`, lit part in blue pencil #2660be.
- **Lines:** draw every edge twice, slightly bowed and uneven, running a little past the corners.
- **Shading:** diagonal hatching, loose on the left face and dense on the right. Leave the top bare, except on the lit part.
- **Labels:** handwritten, in Caveat. Arrowheads are two open strokes.

**Avoid:** perfectly straight lines, solid fills, printed-looking text.

---

## 4. Old engraving

![Old engraving](previews/old-engraving.png)

**Feel:** an etched plate from a vintage manual. Code: `engraving()` in `examples/styles.html`.

- **Colour:** cream #efe6cf, ink #1d1813, lit part in red #a3261c.
- **Lines:** heavy outer silhouette 1.3, inner edges 0.7.
- **Shading:** tone comes only from line density. Parallel lines follow the left face, with closer lines and vertical cross-hatching on the right.
- **Shadow:** evenly ruled horizontal lines under each object.
- **Labels:** italic serif, such as Georgia.

**Avoid:** grey fills, gradients, modern sans-serif text.

---

## Rules for every style

- One thing leads the eye at any moment.
- Labels are short, at least 11px, and never cross a line or an object.
- Objects have believable proportions, and every line ends on something.
- The style should still be recognisable without its colours.
- No real logos, brand characters or invented numbers.

## Adding a style

It must differ in line, shading, texture and lettering, not only in colour. Add a renderer to `examples/styles.html`, a picture to `previews/`, and a section here with the same headings.
