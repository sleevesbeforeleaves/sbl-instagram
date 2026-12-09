"""Original royalty-free background loops, synthesized with numpy (no samples, no copyrighted melodies).
make(style, seconds, path). Styles (all original mood music, never an existing theme):
calm (default ambient), chiptune (8-bit gaming), epic (slow heroic swell), desert (desert epic), space (space opera),
fantasy (pastoral quest), cyber (neon sci-fi), gothic (brooding dark city), hero (superhero action),
adventure (treasure-hunt march), spooky (suspense/creature feature)."""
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

def _sine(f, n, vib=0.0, vr=5.0):
    t = np.arange(n) / SR; return np.sin(2*np.pi*f*t + (vib*f/vr)*np.sin(2*np.pi*vr*t))
def _drum(f0, f1, dur, decay):
    n = int(dur*SR); t = np.arange(n)/SR
    return np.sin(2*np.pi*(f0*np.exp(-t/decay)+f1)*t) * np.exp(-t/(dur/3))
def _noise(dur, seed, decay=0.02):
    n = int(dur*SR); return np.random.RandomState(seed).uniform(-1,1,n)*np.exp(-np.arange(n)/(SR*decay))
def _pad(root, ch, n, kind="saw", a=0.5, r=0.8, det=1.004):
    f = saw if kind == "saw" else (tri if kind == "tri" else (lambda fr, m: np.sin(2*np.pi*fr*np.arange(m)/SR)))
    return sum(f(hz(root+c)*d, n) for c in ch for d in (1.0, det)) / (2*len(ch)) * env(n, a=a, r=r)

def genre(style, buf, seconds):
    """Original genre-mood loops (moods only, never any existing theme or melody)."""
    rng = np.random.RandomState(7)
    if style == "desert":   # vast desert epic: drone, frame drums, phrygian-dominant flute
        beat = 60/66; bars = int(seconds/(beat*4))+1; scale = [0,1,4,5,7,8,10,12]; root = 50
        phrase = [0,1,4,1,0,-1,0,5, 4,5,7,5,4,1,4,0]
        for b in range(bars):
            t0 = b*beat*4; n = int(beat*4*SR)
            put(buf, t0, 0.35*_sine(hz(root-12), n)*env(n, a=1.0, r=1.0))
            put(buf, t0, 0.18*_sine(hz(root-5), n)*env(n, a=1.0, r=1.0))
            for i, s in enumerate([0, 1.5, 2, 3, 3.5]):
                put(buf, t0+s*beat, (0.5 if i in (0,3) else 0.25)*_drum(120, 55, 0.35, 0.05))
            for k in range(2):
                deg = phrase[(b*2+k) % len(phrase)]; m = int(beat*2*SR)
                note = root+12+(scale[deg] if deg >= 0 else -2)
                put(buf, t0+k*beat*2, 0.22*_sine(hz(note), m, vib=0.006)*env(m, a=0.15, r=0.5))
    elif style == "space":  # space-opera: brassy major pads, timpani, string ostinato, original motif
        beat = 60/96; bars = int(seconds/(beat*4))+1
        chords = [(48,[0,4,7]),(46,[0,4,7]),(53,[0,4,7]),(48,[0,4,7])]  # C Bb F C
        motif = [0,7,9,7,12,11,7,4]
        for b in range(bars):
            root, ch = chords[b % 4]; t0 = b*beat*4; n = int(beat*4*SR)
            put(buf, t0, 0.22*_pad(root+12, ch, n, a=0.25, r=0.5))
            put(buf, t0, 0.5*_drum(90, 50, 0.6, 0.08)); put(buf, t0+beat*3.5, 0.3*_drum(90, 50, 0.4, 0.08))
            for i in range(8):
                m = int(beat/2*SR); put(buf, t0+i*beat/2, 0.08*saw(hz(root+24+ch[i % 3]), m)*env(m, r=0.08))
            for i in range(2):
                m = int(beat*2*SR); put(buf, t0+i*beat*2, 0.14*_pad(root+24+motif[(b*2+i) % 8], [0], m, a=0.08, r=0.4))
    elif style == "fantasy":  # pastoral fantasy quest: harp arpeggios, flute, soft strings
        beat = 60/80; bars = int(seconds/(beat*3))+1
        chords = [(50,[0,4,7]),(47,[0,3,7]),(43,[0,4,7]),(45,[0,4,7])]  # D Bm G A
        for b in range(bars):
            root, ch = chords[b % 4]; t0 = b*beat*3; n = int(beat*3*SR)
            put(buf, t0, 0.18*_pad(root+12, ch, n, kind="tri", a=0.6, r=0.8))
            for i in range(6):
                m = int(1.2*SR); tt = np.arange(m)/SR
                note = root+12+[0,7,12,16,12,7][i] + (ch[1]-4 if i == 3 else 0)
                put(buf, t0+i*beat/2, 0.16*np.sin(2*np.pi*hz(note)*tt)*np.exp(-tt*3))
            m = int(beat*3*SR); note = root+24+[7,4,9,7][b % 4] - (0 if b % 8 < 4 else 2)
            put(buf, t0, 0.12*_sine(hz(note), m, vib=0.004)*env(m, a=0.3, r=0.8))
    elif style == "cyber":  # neon cyber/sci-fi: pulsing synth bass, airy pad, hats
        beat = 60/110; step = beat/4; bars = int(seconds/(beat*4))+1
        roots = [45,45,41,43]
        for b in range(bars):
            root = roots[b % 4]; t0 = b*beat*4; n = int(beat*4*SR)
            put(buf, t0, 0.14*_pad(root+24, [0,3,7,10], n, a=0.8, r=0.8, det=1.008))
            for i in range(16):
                m = int(step*SR); put(buf, t0+i*step, 0.18*saw(hz(root-12+(12 if i % 4 == 2 else 0)), m)*env(m, r=0.04))
                if i % 2: put(buf, t0+i*step, 0.04*_noise(0.03, i, 0.008))
            for i in range(4): put(buf, t0+i*beat, 0.4*_drum(100, 45, 0.15, 0.02))
    elif style == "gothic":  # brooding dark city: low string ostinato, organ pad, big hits
        beat = 60/84; bars = int(seconds/(beat*4))+1
        roots = [38,38,34,36]
        for b in range(bars):
            root = roots[b % 4]; t0 = b*beat*4; n = int(beat*4*SR)
            put(buf, t0, 0.16*_pad(root+12, [0,3,7,12], n, kind="tri", a=0.4, r=0.6))
            for i in range(8):
                m = int(beat/2*SR); put(buf, t0+i*beat/2, 0.14*saw(hz(root+[0,0,3,0,0,5,3,2][i]), m)*env(m, r=0.06))
            put(buf, t0, 0.6*_drum(70, 40, 0.8, 0.1))
    elif style == "hero":  # superhero action: driving ostinato, power chords, snare backbeat
        beat = 60/120; bars = int(seconds/(beat*4))+1
        chords = [(45,[0,7,12]),(41,[0,7,12]),(43,[0,7,12]),(40,[0,7,12])]
        for b in range(bars):
            root, ch = chords[b % 4]; t0 = b*beat*4; n = int(beat*4*SR)
            put(buf, t0, 0.18*_pad(root+12, ch, n, a=0.05, r=0.3))
            for i in range(8):
                m = int(beat/2*SR); put(buf, t0+i*beat/2, 0.1*saw(hz(root+24+[0,0,7,0,0,7,12,7][i]), m)*env(m, r=0.05))
            for i in range(4):
                put(buf, t0+i*beat, 0.45*_drum(110, 50, 0.15, 0.02))
                if i % 2: put(buf, t0+i*beat, 0.18*_noise(0.15, b*4+i, 0.04))
    elif style == "adventure":  # treasure-hunt march: bouncy bass, brass stabs
        beat = 60/116; bars = int(seconds/(beat*4))+1
        chords = [(48,[0,4,7]),(53,[0,4,7]),(55,[0,4,7]),(48,[0,4,7])]
        for b in range(bars):
            root, ch = chords[b % 4]; t0 = b*beat*4
            for i in range(4):
                m = int(beat*SR); put(buf, t0+i*beat, 0.25*tri(hz(root-12+(7 if i % 2 else 0)), m)*env(m, r=0.1))
                if i % 2:
                    m = int(beat*0.45*SR); put(buf, t0+i*beat, 0.16*_pad(root+12, ch, m, a=0.01, r=0.1))
            m = int(beat*2*SR); put(buf, t0+beat*2, 0.12*_pad(root+24+[4,7,9,12][b % 4], [0], m, a=0.03, r=0.3))
            put(buf, t0, 0.35*_drum(100, 50, 0.3, 0.04))
    elif style == "spooky":  # suspense / creature feature: glidey whistle, low pad, ticks
        beat = 60/70; bars = int(seconds/(beat*4))+1
        for b in range(bars):
            t0 = b*beat*4; n = int(beat*4*SR); root = [45,44,45,41][b % 4]
            put(buf, t0, 0.15*_pad(root+12, [0,3,6], n, kind="sine", a=1.0, r=1.0, det=1.01))
            tt = np.arange(n)/SR; f = hz(root+24)*(1+0.12*np.sin(2*np.pi*tt/(beat*4)))
            put(buf, t0, 0.08*np.sin(2*np.pi*np.cumsum(f)/SR + 0.3*np.sin(2*np.pi*6*tt))*env(n, a=0.8, r=0.8))
            for i in range(8): put(buf, t0+i*beat/2, 0.05*_noise(0.02, i, 0.004))
    else:
        return False
    return True

def make(style="chiptune", seconds=40, path="music.wav"):
    n_total = int(seconds * SR); buf = np.zeros(n_total + SR)
    prog = [(57, [0, 3, 7]), (53, [0, 4, 7]), (48, [0, 4, 7]), (55, [0, 4, 7])]  # Am F C G
    if genre(style, buf, seconds):
        pass
    elif style == "calm":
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
