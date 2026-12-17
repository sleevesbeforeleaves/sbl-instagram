import sys,pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.as_uri()
H=f"""<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#2e7d32;font-family:Poppins,Arial;text-align:center;position:relative;overflow:hidden;color:#fff}}
div,img.a{{position:absolute;left:0;right:0}}
.brand{{top:30px;display:flex;align-items:center;justify-content:center;gap:18px;font-size:34px;font-weight:800}}
.brand img{{width:80px;height:80px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
.tag{{top:140px;left:50%;right:auto;transform:translateX(-50%);background:#ffe44d;color:#1b5e20;font-size:30px;font-weight:800;padding:8px 26px;border-radius:40px;letter-spacing:2px}}
.s{{top:212px;font-size:64px;font-weight:800;line-height:1.18}}
img.a{{top:430px;left:200px;width:680px}}
.p{{top:905px;font-size:70px;font-weight:800;color:#ffe44d}}
.k{{top:1000px;font-size:36px;font-weight:600;line-height:1.35}}
.w{{top:1135px;font-size:36px;font-weight:800}}
.c{{top:1214px;font-size:32px;font-weight:700;opacity:.9}} .f{{top:1268px;font-size:34px;font-weight:700}}</style>
<div class=brand><img src="{R}/emblem.png">Sleeves Before Leaves</div>
<div class=tag>COMMANDER UPDATE</div>
<div class=s>Griselbrand and<br>Sylvan Primordial<br>are BACK.</div>
<img class=a src="{R}/art/danger-deck.svg">
<div class=p>Your deck is in danger.</div>
<div class=k>One pays 7 life and draws 7 cards.<br>The other blows up your stuff and grabs Forests.</div>
<div class=w>We've got Griselbrand in stock. Swipe &rarr;</div>
<div class=c>Singles &bull; Sealed &bull; Graded</div><div class=f>sleevesbeforeleaves.com</div>"""
f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False); f.write(H); f.close()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto(pathlib.Path(f.name).as_uri()); g.wait_for_timeout(500); g.screenshot(path=sys.argv[1]); b.close()
