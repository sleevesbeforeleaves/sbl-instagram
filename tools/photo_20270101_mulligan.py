import sys,pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.as_uri()
H=f"""<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#2e7d32;font-family:Poppins,Arial;text-align:center;position:relative;overflow:hidden;color:#fff}}
div,img.a{{position:absolute;left:0;right:0}}
.brand{{top:22px;display:flex;align-items:center;justify-content:center;gap:18px;font-size:30px;font-weight:800}}
.brand img{{width:70px;height:70px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
.s{{top:125px;font-size:70px;font-weight:800;line-height:1.14}}
img.a{{top:400px;left:170px;width:740px;filter:drop-shadow(0 10px 20px rgba(0,0,0,.4))}}
.p{{top:905px;font-size:76px;font-weight:900;color:#ffe44d;line-height:1.08}}
.h{{top:1175px;font-size:70px;font-weight:900;line-height:1.1}}</style>
<div class=brand><img src="{R}/emblem.png">Sleeves Before Leaves</div>
<div class=s>My 2026 opening hand<br>was rough.</div>
<img class=a src="{R}/art/card-hand-nobadge.svg">
<div class=p>SO I'M TAKING<br>A MULLIGAN ON<br>THE WHOLE YEAR.</div>
<div class=h>🎆 Happy New Year! 🎆</div>"""
f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False,dir=str(pathlib.Path(__file__).parent)); f.write(H); f.close()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto(pathlib.Path(f.name).as_uri()); g.wait_for_timeout(600); g.screenshot(path=sys.argv[1]); b.close()
pathlib.Path(f.name).unlink()
