"""Contact sheet of an animated page at chosen times. Reports page errors."""
import argparse, io, math, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright
a = argparse.ArgumentParser(); a.add_argument('page'); a.add_argument('--times', default='0'); a.add_argument('--out', default='sheet.png'); a.add_argument('--width', type=int, default=1100); a.add_argument('--cols', type=int, default=2)
a = a.parse_args(); errors, shots = [], []
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={'width': a.width, 'height': 900})
    g.on('pageerror', lambda e: errors.append(str(e)))
    g.goto(pathlib.Path(a.page).resolve().as_uri() + '#still')
    for t in map(float, a.times.split(',')):
        g.evaluate('t => window.seek && window.seek(t)', t)
        shots.append(Image.open(io.BytesIO(g.locator('#v').screenshot())).convert('RGB'))
    b.close()
w, h = shots[0].size; cols = min(a.cols, len(shots))
sheet = Image.new('RGB', (cols * (w + 8), math.ceil(len(shots) / cols) * (h + 8)), '#888')
for i, s in enumerate(shots): sheet.paste(s, (i % cols * (w + 8) + 4, i // cols * (h + 8) + 4))
sheet.save(a.out); print(a.out, 'errors:', errors); sys.exit(bool(errors))
