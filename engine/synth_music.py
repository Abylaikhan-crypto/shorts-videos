"""Own background music, no AI service: python synth_music.py -> music/<mood>_<i>.wav (48k stereo, ~36 s, loop-friendly)."""
import numpy as np, soundfile as sf
from scipy import signal
SR = 48000
def f(m): return 440 * 2 ** ((m - 69) / 12)
def piano(m, d, v):
    n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n); f0 = f(m)
    for k in range(1, 9):
        fk = f0 * k * np.sqrt(1 + 0.0004 * k * k)
        if fk > 9000: break
        x += np.sin(2 * np.pi * fk * t) * np.exp(-t * (0.9 + 0.55 * k) * (f0 / 262) ** 0.4) / k ** (1.7 - 0.5 * v)
    x *= np.minimum(1, t / 0.004); r = min(n, 4800); x[-r:] *= np.linspace(1, 0, r); return x * v
def pad(m, d, v, bright=900):
    n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n); rs = np.random.default_rng(m)
    for det in (-0.07, 0.0, 0.08):
        ph = 2 * np.pi * f(m + det) * t + 0.15 * np.sin(2 * np.pi * 5.1 * t + det * 20)
        for k in range(1, 7): x += np.sin(k * ph + rs.random() * 6) / k * np.exp(-f(m) * k / bright)
    a = np.minimum(1, t / 1.4) * np.minimum(1, (d - t) / 1.4); return x * np.clip(a, 0, 1) * v * 0.3
def bell(m, d, v):
    n = int(d * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f(m) * r * t) * np.exp(-t * q) * g for r, q, g in ((1, 2.2, 1), (2.76, 5, .35), (5.4, 9, .15))) * v * np.minimum(1, t / .002)
def pulse(m, v):
    t = np.arange(int(.22 * SR)) / SR; return np.sin(2 * np.pi * f(m) * t) * np.exp(-t * 16) * v
rng = np.random.default_rng(3)
IR = np.stack([rng.standard_normal(int(2.6 * SR)) * np.exp(-np.arange(int(2.6 * SR)) / SR * 2.4) for _ in "LR"], 1)
IR = signal.sosfilt(signal.butter(2, 4200, output="sos", fs=SR), IR, axis=0); IR /= np.sqrt((IR ** 2).sum(0))
def make(name, chords, beat, style, seed):
    r = np.random.default_rng(seed); bar = beat * 4; T = bar * len(chords) + 3; B = np.zeros((int(T * SR) + SR, 2))
    def put(x, t, p=0.0):
        i = int(max(0, t) * SR); n = min(len(x), len(B) - i); B[i:i + n, 0] += x[:n] * (1 - p) ; B[i:i + n, 1] += x[:n] * (1 + p)
    for b, ch in enumerate(chords):
        t0 = b * bar; root = ch[0]
        for m in ch[1:]: put(pad(m, bar + 1.4, .5 if style != "dark" else .7, 700 if style in ("dark", "tense") else 1100), t0, r.uniform(-.3, .3))
        put(pad(root - 12, bar + 1.4, .7, 500), t0)
        h = lambda: r.uniform(-.012, .012)
        if style in ("sad", "warm"):
            put(piano(root, 4, .5), t0 + h() + .012)
            pat = [ch[1], ch[2], ch[3], ch[2]] if style == "sad" else [ch[1], ch[2], ch[3], ch[2] + 12, ch[3], ch[2], ch[1] + 12, ch[3]]
            st = bar / len(pat)
            for k, m in enumerate(pat): put(piano(m, 3, r.uniform(.22, .34)), t0 + k * st + h() + .02, -.15)
            mel = ch[1 + (b + seed) % 3] + 12
            if b % 2 == 0: put(piano(mel, 4, .45), t0 + beat + h() + .02, .2)
            if b % 4 == 3: put(piano(mel + (2 if style == "warm" else -1) if False else ch[2] + 12, 4, .4), t0 + 2.5 * beat, .2)
        if style == "mystery":
            for k in range(8):
                if r.random() < .62: put(bell(ch[1 + (k * 2 + b) % 3] + 24, 2.5, r.uniform(.08, .2)), t0 + k * beat / 2 + h() + .02, r.uniform(-.5, .5))
            put(piano(root, 3, .35), t0)
        if style == "tense":
            for k in range(8): put(pulse(root - 12, .55 if k % 4 == 0 else .3), t0 + k * beat / 2)
            for k in range(16): put(piano(ch[1 + k % 3], .35, .10 + .05 * (k % 4 == 0)), t0 + k * beat / 4, .3 * (-1) ** k)
        if style == "dark":
            put(pulse(root - 24, .9), t0); put(pulse(root - 24, .5), t0 + .3)
            if b % 2: put(piano(ch[3] + 12, 5, .3), t0 + 2 * beat, .3)
    wet = np.stack([signal.fftconvolve(B[:, c], IR[:, c])[:len(B)] for c in (0, 1)], 1)
    x = B * .75 + wet * .28; x = signal.sosfilt(signal.butter(2, 45, "high", output="sos", fs=SR), x, axis=0)
    x = x[:int((bar * len(chords) + 1.5) * SR)]; x /= np.abs(x).max() / .7; sf.write(f"music/{name}.wav", x.astype(np.float32), SR); print(name, round(len(x) / SR, 1))
Am, F, Cc, Gg, Dm, Em, E = [45, 60, 64, 69], [41, 60, 65, 69], [48, 60, 64, 67], [43, 59, 62, 67], [50, 62, 65, 69], [40, 59, 64, 67], [40, 59, 64, 68]
Bb, Eb = [46, 58, 62, 65], [51, 58, 63, 67]
make("sad_0", [Am, F, Cc, Gg, Am, F, Dm, E], 1.0, "sad", 1); make("sad_1", [Dm, Am, F, Cc, Dm, Am, E, Am], 1.0, "sad", 2)
make("warm_0", [Cc, Gg, Am, F, Cc, Gg, F, Cc], .92, "warm", 3); make("warm_1", [F, Cc, Gg, Am, F, Cc, Dm, Gg], .92, "warm", 4)
make("mystery_0", [Am, Em, F, E, Am, Dm, F, E], .95, "mystery", 5); make("mystery_1", [Dm, Bb, Am, Am, Dm, Bb, E, E], .95, "mystery", 6)
make("tense_0", [Am, Am, F, F, Dm, Dm, E, E], .68, "tense", 7); make("tense_1", [Dm, Dm, Bb, Bb, Am, Am, E, E], .68, "tense", 8)
make("dark_0", [Am, Bb, Am, E, Am, Bb, Dm, E], 1.1, "dark", 9)
# comic_0.wav (pizzicato + clarinet, for ink-style comedy) is generated separately and kept in engine/music_keep/
