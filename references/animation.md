# Animation

## Page contract

Every animated page must provide:

- `window.seek(t)`: draws the frame at `t` seconds from `t` alone. No state carried between frames, no `Math.random()` while drawing. Use seeded randomness when building.
- `window.DURATION`: length in seconds.
- `id="v"` on the picture, and `class="c"` on playback controls, so scripts can capture one and hide the other.
- `#still` in the address starts it paused. Reduced motion does the same and shows the finished frame.

## Moves

- **Draw on:** `pathLength=1`, then animate `stroke-dashoffset` from 1 to 0, staggered across a group.
- **Travel:** one object carries the story from step to step, on arcs rather than straight lines.
- **React:** things respond when touched. A button fills, a box squashes by about 7%, a door slides.
- **Camera:** pan to the next scene just before the object arrives. Ease in and out.
- **Parallax:** distant background moves at about half speed.
- **Finish:** a clear end state, held for a second, then loop.

## Timing

Allow 3 to 5 seconds per step. Start drawing the next scene as the camera begins to move. Wheels turn by distance travelled divided by radius. Keep captions on screen for the whole step.
