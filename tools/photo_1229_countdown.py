import sys,pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.as_uri()
H=f"""<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#2e7d32;font-family:Poppins,Arial;text-align:center;position:relative;overflow:hidden;color:#fff}}
div,img.a{{position:absolute;left:0;right:0}}
.brand{{top:22px;display:flex;align-items:center;justify-content:center;gap:18px;font-size:30px;font-weight:800}}
.brand img{{width:70px;height:70px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
.s{{top:100px;font-size:44px;font-weight:800;line-height:1.14}}
img.a{{top:290px;left:230px;width:600px;filter:drop-shadow(0 10px 20px rgba(0,0,0,.4))}}
.p{{top:745px;font-size:60px;font-weight:900;color:#ffe44d;line-height:1.08}}
.p2{{top:885px;font-size:30px;font-weight:700;line-height:1.2;padding:0 60px}}
.c{{top:1020px;font-size:36px;line-height:1.15;font-weight:800;color:#ffe44d}}
.pill{{top:1115px;left:70px;right:70px;background:#fff;color:#1b3d1d;border-radius:36px;padding:12px 16px;font-size:24px;font-weight:800;line-height:1.25}}
.f{{top:1226px;font-size:28px;font-weight:600;color:#d8efd6}} .g{{top:1266px;font-size:38px;font-weight:800}}</style>
<div class=brand><img src="{R}/emblem.png">Sleeves Before Leaves</div>
<div class=s>New Year's Eve is almost here.<br>Normal people count down to midnight.<br>Nerds count down to:</div>
<img class=a src="{R}/art/party-nerd-box.svg">
<div class=p>"3... 2... 1... CRACK THE PACK!"</div>
<div class=p2>Follow us for singles for your deck, sealed packs to crack and graded cards for the collectors. Orders ship in 1-2 business days.</div>
<div class=c>Now go start the year by making your friends cry.</div>
<div class=pill>Selling us cards? Take store credit and get more: 70% of market value vs 65% cash on $5+ cards and collections. Final offer depends on condition.</div>
<div class=f>Singles • Sealed • Graded</div><div class=g>sleevesbeforeleaves.com</div>"""
f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False,dir=str(pathlib.Path(__file__).parent)); f.write(H); f.close()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto(pathlib.Path(f.name).as_uri()); g.wait_for_timeout(600); g.screenshot(path=sys.argv[1]); b.close()
pathlib.Path(f.name).unlink()
