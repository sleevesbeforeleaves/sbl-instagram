import sys,pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.as_uri()
H=f"""<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#2e7d32;font-family:Poppins,Arial;text-align:center;position:relative;overflow:hidden;color:#fff}}
div,img.a{{position:absolute;left:0;right:0}}
.brand{{top:22px;display:flex;align-items:center;justify-content:center;gap:18px;font-size:30px;font-weight:800}}
.brand img{{width:70px;height:70px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
.s{{top:112px;font-size:62px;font-weight:800;line-height:1.14}}
img.a{{top:280px;left:230px;width:620px;filter:drop-shadow(0 10px 20px rgba(0,0,0,.4))}}
.p{{top:810px;font-size:68px;font-weight:900;color:#ffe44d;line-height:1.08}}
.h{{top:1062px;font-size:66px;font-weight:900;line-height:1.1}}
.c{{top:1185px;font-size:38px;font-weight:700;line-height:1.25;color:#d8efd6;padding:0 60px}}</style>
<div class=brand><img src="{R}/emblem.png">Sleeves Before Leaves</div>
<div class=s>My 2027 resolution:<br>finally sort the bulk.</div>
<img class=a src="{R}/art/closet-pile.svg">
<div class=p>JANUARY 2ND:<br>I BOUGHT ONE MORE<br>PACK INSTEAD.</div>
<div class=h>🎆 Happy New Year! 🎆</div>
<div class=c>What resolutions are you making for 2027?<br>Comment below!</div>"""
f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False,dir=str(pathlib.Path(__file__).parent)); f.write(H); f.close()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto(pathlib.Path(f.name).as_uri()); g.wait_for_timeout(600); g.screenshot(path=sys.argv[1]); b.close()
pathlib.Path(f.name).unlink()
