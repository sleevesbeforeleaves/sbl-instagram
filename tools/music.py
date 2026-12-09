"""Original royalty-free background loops, synthesized with numpy (no samples, no copyrighted melodies).
make(style, seconds, path): style 'chiptune' (bouncy 8-bit adventure) or 'epic' (slow heroic minor-key swell)."""
import numpy as np, wave
SR = 22050
def hz(n): return 440.0 * 2 ** ((n - 69) / 12)
def env(n, a=0.005, r=0.08):
    e = np.ones(n); na = max(1, int(a*SR)); nr = max(1, int(r*SR))
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def sq(f, n, duty=0.5):
    t = np.arange(n) / SR; return np.where((t * f) % 1 < duty, 1.0, -1.0)
def tri(f, n):
    t = np.arange(n) / SR; return 2 * np.abs(2 * ((t * f) % 1) - 1) - 1
def saw(f, n):
    t = np.arange(n) / SR; return 2 * ((t * f) % 1) - 1
def put(buf, start, sig):
    s = int(start * SR); e = min(len(buf), s + len(sig))
    if s < len(buf): buf[s:e] += sig[:e - s]
def make(style="chiptune", seconds=40, path="music.wav"):
    n_total = int(seconds * SR); buf = np.zeros(n_total + SR)
    prog = [(57, [0, 3, 7]), (53, [0, 4, 7]), (48, [0, 4, 7]), (55, [0, 4, 7])]  # Am F C G
    if style == "calm":
        bpm = 60; beat = 60 / bpm; bars = int(seconds / (beat * 4)) + 1
        chords = [(48, [0, 4, 7, 11]), (45, [0, 3, 7, 10]), (53, [0, 4, 7, 11]), (55, [0, 4, 7, 10])]  # Cmaj7 Am7 Fmaj7 G7
        pent = [0, 2, 4, 7, 9]
        for b in range(bars):
            root, ch = chords[b % 4]; t0 = b * beat * 4; n = int(beat * 4 * SR)
            pad = sum(np.sin(2 * np.pi * hz(root + 12 + c) * np.arange(n) / SR) for c in ch) / len(ch)
            put(buf, t0, 0.5 * pad * env(n, a=1.4, r=1.6))
            put(buf, t0, 0.35 * np.sin(2 * np.pi * hz(root - 12) * np.arange(n) / SR) * env(n, a=0.8, r=1.6))
            rng = np.random.RandomState(b)
            for i in range(4):
                m = int(2.2 * SR); note = root + 24 + pent[rng.randint(0, 5)]
                tt = np.arange(m) / SR
                put(buf, t0 + i * beat + 0.5 * (i % 2), 0.22 * np.sin(2 * np.pi * hz(note) * tt) * np.exp(-tt * 2.2) * env(m, a=0.01, r=0.3))
    elif style == "chiptune":
        bpm = 132; beat = 60 / bpm; step = beat / 2; bars = int(seconds / (beat * 4)) + 1
        for b in range(bars):
            root, ch = prog[b % 4]; t0 = b * beat * 4
            for i in range(8):
                n = int(step * SR); t = t0 + i * step
                put(buf, t, 0.30 * tri(hz(root - 12 + (0 if i % 2 == 0 else 12)), n) * env(n, r=0.05))
                note = root + 12 + ch[[0, 1, 2, 1, 2, 1, 0, 2][i] % 3] + (12 if i in (4, 6) else 0)
                put(buf, t, 0.16 * sq(hz(note), n, 0.25) * env(n, r=0.06))
            mel = [0, 2, 3, 7, 5, 3, 2, 0][(b % 2) * 0 : ][:8] if False else [12, 14, 15, 19, 17, 15, 14, 12]
            for i in range(0, 8, 2):
                n = int(step * 2 * SR)
                put(buf, t0 + i * step, 0.13 * sq(hz(root + 24 + [0, 3, 7, 5][i // 2] - (0 if b % 2 == 0 else 2)), n, 0.5) * env(n, r=0.12))
            kn = int(0.08 * SR)
            for i in range(4):
                put(buf, t0 + i * beat, 0.35 * np.sin(2 * np.pi * (110 * np.exp(-np.arange(kn) / (SR * 0.02)) + 45) * np.arange(kn) / SR) * env(kn, r=0.03))
            for i in range(8):
                hn = int(0.03 * SR); put(buf, t0 + i * step + step / 2 * (i % 2), 0.05 * np.random.RandomState(i).uniform(-1, 1, hn) * env(hn, r=0.02))
    else:
        bpm = 72; beat = 60 / bpm; bars = int(seconds / (beat * 4)) + 1
        for b in range(bars):
            root, ch = prog[b % 4]; t0 = b * beat * 4; n = int(beat * 4 * SR)
            pad = sum(saw(hz(root + 0 + c) * d, n) for c in ch for d in (1.0, 1.004)) / 6
            put(buf, t0, 0.18 * pad * env(n, a=0.6, r=0.8))
            put(buf, t0, 0.30 * tri(hz(root - 24), n) * env(n, a=0.05, r=0.3))
            for i in range(8):
                m = int(beat * SR / 2)
                put(buf, t0 + i * beat / 2, 0.10 * tri(hz(root + 12 + ch[i % 3] + 12 * (i % 2)), m) * env(m, r=0.15))
            for i in (0, 2):
                dn = int(0.25 * SR); put(buf, t0 + i * beat, 0.5 * np.sin(2 * np.pi * (90 * np.exp(-np.arange(dn) / (SR * 0.06)) + 38) * np.arange(dn) / SR) * env(dn, r=0.1))
    out = buf[:n_total]; out /= max(1e-6, np.abs(out).max()); out *= 0.9
    fade = int(1.5 * SR); out[-fade:] *= np.linspace(1, 0, fade)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
    return path
if __name__ == "__main__":
    import sys; make(sys.argv[1] if len(sys.argv) > 1 else "chiptune", 30, "music-" + (sys.argv[1] if len(sys.argv) > 1 else "chiptune") + ".wav")
