import sys,pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.as_uri()
H=f"""<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#2e7d32;font-family:Poppins,Arial;text-align:center;position:relative;overflow:hidden;color:#fff}}
div,img.a{{position:absolute;left:0;right:0}}
.brand{{top:22px;display:flex;align-items:center;justify-content:center;gap:18px;font-size:30px;font-weight:800}}
.brand img{{width:70px;height:70px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
.s{{top:108px;font-size:52px;font-weight:800;line-height:1.14}}
img.a{{top:270px;left:190px;width:700px;filter:drop-shadow(0 10px 20px rgba(0,0,0,.4))}}
.p{{top:820px;font-size:66px;font-weight:900;color:#ffe44d;line-height:1.06}}
.p2{{top:960px;font-size:42px;font-weight:800;line-height:1.15}}
.pill{{top:1080px;left:70px;right:70px;background:#fff;color:#1b3d1d;border-radius:36px;padding:14px 16px;font-size:26px;font-weight:800;line-height:1.25}}
.f{{top:1226px;font-size:28px;font-weight:600;color:#d8efd6}} .g{{top:1266px;font-size:38px;font-weight:800}}</style>
<div class=brand><img src="{R}/emblem.png">Sleeves Before Leaves</div>
<div class=s>Your order ships in<br>1-2 business days.</div>
<img class=a src="{R}/art/speedy-box.svg">
<div class=p>THAT'S FASTER THAN<br>YOUR FRIEND'S TURN.</div>
<div class=p2>Free shipping on orders over $500.<br>(He is still staring at his hand.)</div>
<div class=pill>Selling us cards? Take store credit and get more: 70% of market value vs 65% cash on $5+ cards and collections. Final offer depends on condition.</div>
<div class=f>Singles • Sealed • Graded</div><div class=g>sleevesbeforeleaves.com</div>"""
f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False,dir=str(pathlib.Path(__file__).parent)); f.write(H); f.close()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto(pathlib.Path(f.name).as_uri()); g.wait_for_timeout(600); g.screenshot(path=sys.argv[1]); b.close()
pathlib.Path(f.name).unlink()
