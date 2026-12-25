import sys,pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.as_uri()
H=f"""<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#2e7d32;font-family:Poppins,Arial;text-align:center;position:relative;overflow:hidden;color:#fff}}
div,img.a{{position:absolute;left:0;right:0}}
.brand{{top:22px;display:flex;align-items:center;justify-content:center;gap:18px;font-size:30px;font-weight:800}}
.brand img{{width:70px;height:70px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
.s{{top:112px;font-size:58px;font-weight:800;line-height:1.14}}
img.a{{top:265px;left:250px;width:580px;filter:drop-shadow(0 10px 20px rgba(0,0,0,.4))}}
.p{{top:890px;font-size:74px;font-weight:900;color:#ffe44d;line-height:1.06}}
.h{{top:1085px;font-size:64px;font-weight:900;line-height:1.1}}
.c{{top:1195px;font-size:34px;font-weight:700;line-height:1.2;color:#d8efd6;padding:0 60px}}</style>
<div class=brand><img src="{R}/emblem.png">Sleeves Before Leaves</div>
<div class=s>Christmas morning.<br>I asked Santa for a booster box.</div>
<img class=a src="{R}/art/sleeved-sock.svg">
<div class=p>HE BROUGHT SOCKS.<br>I SLEEVED THEM ANYWAY.</div>
<div class=h>🎄 Happy Holidays! 🎁</div>
<div class=c>From all of us nerds to all of you nerds.<br>Go play some games with the people you love.</div>"""
f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False,dir=str(pathlib.Path(__file__).parent)); f.write(H); f.close()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto(pathlib.Path(f.name).as_uri()); g.wait_for_timeout(600); g.screenshot(path=sys.argv[1]); b.close()
pathlib.Path(f.name).unlink()
