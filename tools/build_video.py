#!/usr/bin/env python3
"""Build a vertical (1080x1920) voiceover video for Sleeves Before Leaves.

Usage: python3 tools/build_video.py spec.json
spec.json: {"out": "videos/2026-12-09.mp4",
            "scenes": [{"html": "<h1>..</h1>", "say": "narration text"}, ...]}
Illustrations: <img class="art" src="ART:card-mountain"> (also golden-ring-card, nerd-hauling, closet-pile; files in tools/art/*.svg, add more as needed). Available CSS classes inside "html": .art (illustration, ~700px wide, centered), h1, .sub, .big, .card (white card; use with .big/.sub/.fine), .pill, .chips>span, .fine
Needs: ffmpeg, playwright (python), pip packages kokoro-onnx + soundfile (installed automatically).
The Kokoro model files are downloaded from GitHub releases on first use (about 350 MB).
"""
import json, os, subprocess, sys, shutil, tempfile, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.environ.get("KOKORO_DIR", "/tmp/kokoro")
BASE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
VOICE = os.environ.get("SBL_VOICE", "bm_george")

TEMPLATE = """<!doctype html><html><head><meta charset="utf-8"><style>
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1920px;font-family:'Poppins',Arial,sans-serif;background:#2e7d32;color:#fff;position:relative;overflow:hidden;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 90px}
.brand{position:absolute;top:120px;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:24px}
.brand img{width:130px;height:130px;border-radius:50%;background:#fff;border:6px solid #fff;object-fit:cover}
.brand span{font-size:44px;font-weight:800;letter-spacing:-1px}
.foot{position:absolute;bottom:150px;left:0;right:0;font-size:40px;font-weight:700;color:#d8efd6}
h1{font-size:112px;line-height:1.05;font-weight:800;letter-spacing:-3px}
.big{font-size:230px;font-weight:800;line-height:1;letter-spacing:-6px}
.sub{font-size:52px;font-weight:600;color:#d8efd6;margin-top:30px;line-height:1.3}
.card{background:#f4f9f1;color:#1a1a1a;border-radius:44px;padding:60px 56px;width:100%;box-shadow:0 14px 40px rgba(0,0,0,.25)}
.card .big{color:#2e7d32}.card .sub{color:#444}
.pill{display:inline-block;background:#fff;color:#2e7d32;font-size:60px;font-weight:800;border-radius:999px;padding:26px 54px;margin-top:44px}
.chips{display:flex;flex-wrap:wrap;gap:14px;justify-content:center;margin-top:34px}.chips span{background:rgba(255,255,255,.18);border-radius:999px;padding:12px 26px;font-size:34px;font-weight:600}
.art{display:block;width:760px;max-width:90%;margin:30px auto 0;filter:drop-shadow(0 10px 24px rgba(0,0,0,.35))}
.fine{font-size:30px;color:#777;margin-top:26px}
</style></head><body>
<div class="brand"><img src="EMBLEM"><span>Sleeves Before Leaves</span></div>
BODY
<div class="foot">sleevesbeforeleaves.com</div>
</body></html>"""

def run(cmd):
    subprocess.run(cmd, shell=True, check=True)

def ensure_model():
    os.makedirs(MODEL_DIR, exist_ok=True)
    for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
        p = os.path.join(MODEL_DIR, f)
        if not os.path.exists(p) or os.path.getsize(p) < 1_000_000:
            print("downloading", f, flush=True)
            urllib.request.urlretrieve(BASE + f, p + ".part")
            os.rename(p + ".part", p)
    try:
        import kokoro_onnx  # noqa
    except ImportError:
        run(f"{sys.executable} -m pip install --break-system-packages -q kokoro-onnx soundfile")

def main(spec_path):
    spec = json.load(open(spec_path))
    out = spec["out"]
    ensure_model()
    import kokoro_onnx, soundfile as sf
    from playwright.sync_api import sync_playwright
    k = kokoro_onnx.Kokoro(os.path.join(MODEL_DIR, "kokoro-v1.0.onnx"), os.path.join(MODEL_DIR, "voices-v1.0.bin"))
    tmp = tempfile.mkdtemp()
    emblem = os.path.join(HERE, "emblem.png")
    vlist, alist = [], []
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        page = br.new_page(viewport={"width": 1080, "height": 1920})
        for i, sc in enumerate(spec["scenes"]):
            html = TEMPLATE.replace("EMBLEM", "file://" + emblem).replace("BODY", __import__("re").sub(r"ART:([a-z0-9-]+)", lambda m: "file://" + os.path.join(os.path.dirname(os.path.abspath(__file__)), "art", m.group(1) + ".svg"), sc["html"]))
            hp = os.path.join(tmp, f"s{i}.html")
            open(hp, "w").write(html)
            page.goto("file://" + hp)
            page.wait_for_timeout(300)
            png = os.path.join(tmp, f"s{i}.png")
            page.screenshot(path=png)
            audio, sr = k.create(sc["say"], voice=VOICE, speed=float(sc.get("speed", os.environ.get("SBL_SPEED", "1.0"))), lang="en-us")
            if sc.get("shh"):
                # TTS reads "shh" as letters, so synthesize a real hushing "shhh" (band-passed noise) before the line
                import numpy as np
                n = int(sr * 0.75)
                nspec = np.fft.rfft(np.random.default_rng(7).standard_normal(n))
                f = np.fft.rfftfreq(n, 1 / sr)
                nspec *= np.exp(-((f - 3200) / 1400) ** 2)
                shh = np.fft.irfft(nspec, n)
                t = np.linspace(0, 1, n)
                shh *= np.minimum(1, t / 0.15) * np.minimum(1, (1 - t) / 0.35)
                shh = shh / np.abs(shh).max() * 0.22 * float(np.abs(audio).max() or 1)
                audio = np.concatenate([shh.astype(audio.dtype), np.zeros(int(sr * 0.2), audio.dtype), audio])
            wav = os.path.join(tmp, f"v{i}.wav")
            sf.write(wav, audio, sr)
            D = round(len(audio) / sr + 0.9, 2)
            run(f'ffmpeg -y -loglevel error -framerate 30 -i {png} -vf "format=yuv420p,loop=-1:1,trim=duration={D},fade=t=in:st=0:d=0.35,fade=t=out:st={D-0.35}:d=0.35" -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p {tmp}/tv{i}.mp4 && mv {tmp}/tv{i}.mp4 {tmp}/vs{i}.mp4')
            run(f'ffmpeg -y -loglevel error -i {wav} -af "adelay=300|300,apad=whole_dur={D}" -ar 44100 -ac 1 -t {D} {tmp}/ta{i}.wav && mv {tmp}/ta{i}.wav {tmp}/as{i}.wav')
            vlist.append(f"file '{tmp}/vs{i}.mp4'"); alist.append(f"file '{tmp}/as{i}.wav'")
            if i == 0:
                shutil.copy(png, os.path.splitext(out)[0] + "-cover.png")
        br.close()
    open(f"{tmp}/vl.txt", "w").write("\n".join(vlist)); open(f"{tmp}/al.txt", "w").write("\n".join(alist))
    run(f"ffmpeg -y -loglevel error -f concat -safe 0 -i {tmp}/vl.txt -c copy {tmp}/vid.mp4")
    run(f"ffmpeg -y -loglevel error -f concat -safe 0 -i {tmp}/al.txt -c:a pcm_s16le {tmp}/aud.wav")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    style = os.environ.get("SBL_MUSIC", spec.get("music", "calm"))
    if style != "off":
        sys.path.insert(0, HERE); import music
        dur = float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {tmp}/aud.wav", shell=True))
        music.make(style, dur + 1, f"{tmp}/music.wav")
        run(f'ffmpeg -y -loglevel error -i {tmp}/aud.wav -i {tmp}/music.wav -filter_complex "[1:a]volume={0.05 if style == "calm" else 0.03},afade=t=in:d=1.0,afade=t=out:st={max(0,dur-1.5):.2f}:d=1.5[m];[0:a]volume=1.0[v];[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]" -map "[a]" -ar 44100 {tmp}/mix.wav')
        run(f"mv {tmp}/mix.wav {tmp}/aud.wav")
    run(f"ffmpeg -y -loglevel error -i {tmp}/vid.mp4 -i {tmp}/aud.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest {out}.part.mp4 && mv {out}.part.mp4 {out}")
    print("wrote", out)

if __name__ == "__main__":
    main(sys.argv[1])
