import sys,pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.as_uri()
H=f"""<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#2e7d32;font-family:Poppins,Arial;text-align:center;position:relative;overflow:hidden;color:#fff}}
div,img.a{{position:absolute;left:0;right:0}}
.brand{{top:22px;display:flex;align-items:center;justify-content:center;gap:18px;font-size:30px;font-weight:800}}
.brand img{{width:70px;height:70px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
.s{{top:108px;font-size:48px;font-weight:800;line-height:1.14}}
img.a{{top:235px;left:230px;width:620px;filter:drop-shadow(0 10px 20px rgba(0,0,0,.4))}}
.p{{top:735px;font-size:58px;font-weight:900;color:#ffe44d;line-height:1.08}}
.p2{{top:885px;font-size:30px;font-weight:700;line-height:1.2;padding:0 60px}}
.c{{top:1040px;font-size:38px;line-height:1.15;font-weight:800;color:#ffe44d}}
.pill{{top:1115px;left:70px;right:70px;background:#fff;color:#1b3d1d;border-radius:36px;padding:12px 16px;font-size:24px;font-weight:800;line-height:1.25}}
.f{{top:1226px;font-size:28px;font-weight:600;color:#d8efd6}} .g{{top:1266px;font-size:38px;font-weight:800}}</style>
<div class=brand><img src="{R}/emblem.png">Sleeves Before Leaves</div>
<div class=s>Me: "I'm done buying cards."<br>Me, four minutes later:</div>
<img class=a src="{R}/art/sinister-grin-nerd.svg">
<div class=p>"JUST ONE MORE DECK."<br><span style="font-size:36px;color:#fff">(It's deck number 11.)</span></div>
<div class=p2>Crack some packs, grab your singles, then toss your list in our free optimizer. It picks from every single we have in stock, and you choose the cheapest copies.</div>
<div class=c>Now go crush game night in style.</div>
<div class=pill>Selling us cards? Take store credit and get more: 70% of market value vs 65% cash on $5+ cards and collections. Final offer depends on condition.</div>
<div class=f>Singles • Sealed • Graded</div><div class=g>sleevesbeforeleaves.com</div>"""
f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False,dir=str(pathlib.Path(__file__).parent)); f.write(H); f.close()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto(pathlib.Path(f.name).as_uri()); g.wait_for_timeout(600); g.screenshot(path=sys.argv[1]); b.close()
pathlib.Path(f.name).unlink()
