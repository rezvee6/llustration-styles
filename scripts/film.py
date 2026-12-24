"""Render an animated page to a silent MP4 by stepping window.seek(t)."""
import argparse, pathlib, subprocess, sys
from playwright.sync_api import sync_playwright
a = argparse.ArgumentParser(); a.add_argument('page'); a.add_argument('--out', default='silent.mp4'); a.add_argument('--size', default='1360x800'); a.add_argument('--fps', type=int, default=30); a.add_argument('--hold', type=float, default=1, help='seconds to hold the last frame')
a = a.parse_args(); w, h = map(int, a.size.split('x'))
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', str(a.fps), '-i', '-', '-vf', f'scale={w}:{h},tpad=stop_mode=clone:stop_duration={a.hold}', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-movflags', '+faststart', a.out], stdin=subprocess.PIPE)
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={'width': w, 'height': h})
    g.goto(pathlib.Path(a.page).resolve().as_uri() + '#still')
    g.add_style_tag(content='body{margin:0!important}main{max-width:none!important;padding:0!important}.c{display:none!important}')
    for i in range(round(g.evaluate('window.DURATION') * a.fps) + 1):
        g.evaluate('t => window.seek(t)', i / a.fps); ff.stdin.write(g.screenshot(type='jpeg', quality=95))
    b.close()
ff.stdin.close(); sys.exit(ff.wait())
