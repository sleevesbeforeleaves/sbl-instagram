import sys,pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.as_uri()
H=f"""<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#2e7d32;font-family:Poppins,Arial;text-align:center;position:relative;overflow:hidden;color:#fff}}
div,img.a{{position:absolute;left:0;right:0}}
.brand{{top:22px;display:flex;align-items:center;justify-content:center;gap:18px;font-size:30px;font-weight:800}}
.brand img{{width:70px;height:70px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
.s{{top:104px;font-size:60px;font-weight:800;line-height:1.08}} .s b{{color:#ffe44d}}
img.a{{top:258px;left:215px;width:650px;border-radius:22px;border:6px solid #fff;box-shadow:0 14px 34px rgba(0,0,0,.5);transform:rotate(-1deg)}}
.badge{{top:270px;left:auto;right:64px;width:auto;background:#ffe44d;color:#1b3d1d;font-size:30px;font-weight:800;padding:8px 22px;border-radius:40px;transform:rotate(5deg);box-shadow:0 6px 16px rgba(0,0,0,.45)}}
.p{{top:1048px;font-size:56px;font-weight:800;color:#ffe44d;line-height:1.1}}
.pill{{top:1182px;left:150px;right:150px;background:#fff;color:#1b3d1d;border-radius:50px;padding:8px;font-size:32px;font-weight:800}}
.f{{top:1252px;font-size:26px;font-weight:600;color:#d8efd6}} .g{{top:1286px;font-size:36px;font-weight:800}}</style>
<div class=brand><img src="{R}/emblem.png">Sleeves Before Leaves</div>
<div class=s>Dune cards just landed.<br><b>In HALO FOIL.</b></div>
<img class=a src="{R}/art/dune-halo-photo.jpg">
<div class=badge>ON THE SITE NOW</div>
<div class=p>Whoever controls the halo foil<br>controls game night.</div>
<div class=pill>The spice must flow into your deck box.</div>
<div class=f>Singles • Sealed • Graded</div><div class=g>sleevesbeforeleaves.com</div>"""
f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False,dir=str(pathlib.Path(__file__).parent)); f.write(H); f.close()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto(pathlib.Path(f.name).as_uri()); g.wait_for_timeout(600); g.screenshot(path=sys.argv[1]); b.close()
pathlib.Path(f.name).unlink()
