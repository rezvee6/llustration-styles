"""Voice and music for a video, from a JSON script. See references/audio.md."""
import argparse, json, pathlib, subprocess, tempfile
import numpy as np, soundfile as sf
SR = 48000; ROOT = pathlib.Path(__file__).resolve().parent.parent
def load(path):
    x, r = sf.read(path); x = x.mean(1) if x.ndim > 1 else x
    return x, r
def trim(x, r):
    i = np.where(abs(x) > .02 * abs(x).max())[0]
    return x[max(0, i[0] - r // 50):i[-1] + r // 16]
def speaker(cfg):
    """Returns say(text, speed) -> samples, rate, for a speaker in the Piper VCTK model."""
    from piper import PiperVoice, SynthesisConfig
    v = PiperVoice.load(str(ROOT / 'models/vits-piper-en_GB-vctk-medium/en_GB-vctk-medium.onnx')); sid = v.config.speaker_id_map[cfg.get('voice', 'p288')]
    def say(text, speed):
        c = list(v.synthesize(text, SynthesisConfig(speaker_id=sid, length_scale=1 / speed)))
        return np.concatenate([x.audio_float_array for x in c]), c[0].sample_rate
    return say
def voice(cfg, base, N):
    out = np.zeros(N); say = None
    for l in cfg['lines']:
        room = l['end'] - l['start']
        if l.get('file'):
            x, r = load(base / l['file']); x = trim(x, r)
        else:
            say = say or speaker(cfg)
            speed = cfg.get('speed', .8)
            for _ in range(4):
                x, r = say(l['text'], speed); x = trim(x, r)
                if len(x) / r <= room: break
                speed *= len(x) / r / room * 1.03
        n = int(len(x) * SR / r); x = np.interp(np.arange(n) * r / SR, np.arange(len(x)), x); x = x / abs(x).max()
        s = int(l['start'] * SR); m = min(n, N - s); out[s:s + m] += x[:m]
        print(f"{l['start']:.2f}-{l['start'] + n / SR:.2f}s", '' if n / SR <= room else 'RUNS OVER', l['text'])
    return out * .8
def music(N):
    rng = np.random.default_rng(3); mus = np.zeros((N, 2)); f = lambda m: 440 * 2 ** ((m - 69) / 12); T = lambda d: np.arange(int(d * SR)) / SR
    def add(t, x, g, pan=0):
        i = max(0, int(t * SR)); x = x[:max(0, N - i)]
        if len(x): mus[i:i + len(x)] += np.outer(x * g, [np.sqrt(.5 - pan / 2), np.sqrt(.5 + pan / 2)])
    def mar(m, d=1.1):
        t = T(d); w = 2 * np.pi * f(m); return (np.sin(w * t) * np.exp(-5 * t) + .28 * np.sin(3.98 * w * t) * np.exp(-16 * t) + .12 * np.sin(2 * w * t) * np.exp(-8 * t)) * np.minimum(1, t / .003) * np.minimum(1, (d - t) / .05)
    def pad(m, d):
        t = T(d); return sum(np.sin(2 * np.pi * f(m) * (1 + c) * h * t) / h ** 2.2 for c in (-.002, .0023) for h in (1, 2, 3)) * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .6)
    def bass(m, d):
        t = T(d); return (np.sin(2 * np.pi * f(m) * t) + .25 * np.sin(4 * np.pi * f(m) * t)) * np.minimum(1, t / .01) * np.exp(-1.6 * t) * np.minimum(1, (d - t) / .05)
    def kick(): t = T(.25); return np.sin(2 * np.pi * (48 * t + 3.2 * (1 - np.exp(-30 * t)))) * np.exp(-16 * t)
    def shaker(): t = T(.07); return np.diff(rng.standard_normal(len(t) + 2), 2) / 3 * np.exp(-65 * t) * np.minimum(1, t / .006)
    end = N / SR - 1.6; bars = max(1, round(end / 2.4)); bar = end / bars; e = bar / 8
    chords = [(36, [60, 64, 67, 71]), (45, [57, 60, 64, 67]), (41, [57, 60, 65, 69]), (43, [59, 62, 67, 71])]
    for b in range(bars):
        r, c = chords[b % 4] if b < bars - 2 or bars < 3 else chords[2 + b - bars + 2]
        for n in c[:3]: add(b * bar, pad(n, bar + .5), .055, (n % 5 - 2) / 6)
        for i, k in enumerate([0, 2, 1, 3, 2, 1, 3, 2]):
            if b == 0 and i % 2: continue
            add(b * bar + i * e + rng.uniform(-.004, .004), mar(c[k] + 12), .12 if i % 2 else .17, .35 if i % 2 else -.35)
        if b > 0: add(b * bar, bass(r, 1.2), .22); add(b * bar + 5 * e, bass(r, .7), .15)
        if b > 1:
            for q in range(4): add(b * bar + q * 2 * e, kick(), .13 if q % 2 else .22)
            for q in range(8): add(b * bar + q * e, shaker(), .05 if q % 2 else .025, .25)
    for i, n in enumerate([60, 64, 67, 72, 76]): add(end + i * .05, mar(n + 12, 1.5), .17, (i - 2) / 6); add(end, pad(n, 1.6), .04)
    add(end, bass(36, 1.5), .24)
    for d, g in ((.31, .22), (.47, .13)):
        s = int(d * SR); w = np.zeros_like(mus); w[s:] = mus[:-s, ::-1] * g; mus += w
    mus[-SR // 2:] *= np.linspace(1, 0, SR // 2)[:, None]
    return mus / abs(mus).max()
if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('script'); a.add_argument('--video'); a.add_argument('--out', default='final.mp4'); a.add_argument('--voice', help='overrides the voice in the script'); a.add_argument('--speed', type=float); a = a.parse_args()
    path = pathlib.Path(a.script); cfg = json.loads(path.read_text()); cfg.update({k: x for k, x in (('voice', a.voice), ('speed', a.speed)) if x}); N = int(cfg['duration'] * SR)
    v = voice(cfg, path.parent, N); w = int(.18 * SR); win = np.hanning(2 * w); win /= win.sum()
    env = np.clip(np.convolve(np.pad((abs(v) > .02).astype(float), (w, w), 'edge'), win, 'same')[w:-w] * 1.4, 0, 1)
    mix = v[:, None] * .75 + np.zeros((N, 2))
    if cfg.get('music', True): mix += music(N) * (.315 * (1 - .6 * env))[:, None]
    with tempfile.TemporaryDirectory() as d:
        wav = f'{d}/mix.wav'; sf.write(wav, mix, SR)
        cmd = ['ffmpeg', '-y', '-loglevel', 'error'] + (['-i', a.video] if a.video else []) + ['-i', wav] + (['-c:v', 'copy'] if a.video else [])
        subprocess.run(cmd + ['-t', str(cfg['duration']), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000'] + (['-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart'] if a.video else []) + [a.out], check=True)
    print(a.out)
