import sys,pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.as_uri()
H=f"""<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#2e7d32;font-family:Poppins,Arial;text-align:center;position:relative;overflow:hidden;color:#fff}}
div,img.a{{position:absolute;left:0;right:0}}
.brand{{top:26px;display:flex;align-items:center;justify-content:center;gap:18px;font-size:32px;font-weight:800}}
.brand img{{width:76px;height:76px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
.paper{{top:128px;left:75px;right:75px;height:1020px;background:#fbf5e3;color:#222;transform:rotate(-1.2deg);box-shadow:0 18px 40px rgba(0,0,0,.45)}}
.tape{{top:110px;left:450px;right:450px;height:48px;background:#e8d98a;opacity:.85;transform:rotate(3deg)}}
.paper div{{left:30px;right:30px}}
.m{{top:8px;font-size:184px;font-weight:800;color:#c62828;letter-spacing:4px;line-height:1.1}}
.t{{top:222px;font-size:54px;font-weight:800}}
img.a{{top:418px;left:315px;width:450px;transform:rotate(-1deg)}}
.s{{top:770px;font-size:36px;font-weight:600;line-height:1.35}}
.p{{top:882px;font-size:52px;font-weight:800;color:#2e7d32;line-height:1.15}}
.c{{top:1178px;font-size:40px;font-weight:800;color:#ffe44d}}
.f{{top:1240px;font-size:34px;font-weight:700}} .g{{top:1294px;font-size:26px;font-weight:600;color:#d8efd6}}</style>
<div class=brand><img src="{R}/emblem.png">Sleeves Before Leaves</div>
<div class=paper><div class=m>MISSING</div><div class=t>ONE (1) CARD SLEEVE</div>
<div class=s>Last seen: mid-shuffle at game night.<br>Left behind: one very exposed card.</div>
<div class=p>Stop checking<br>under the couch.</div></div>
<div class=tape></div>
<img class=a src="{R}/art/lost-sleeve.svg">
<div class=c>We sell single sleeves. Swipe 👉</div>
<div class=f>sleevesbeforeleaves.com</div><div class=g>Singles • Sealed • Graded</div>"""
H=H.replace("top:222px","top:222px").replace(".s{top:770px",".s{top:770px")
f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False); f.write(H); f.close()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto(pathlib.Path(f.name).as_uri()); g.wait_for_timeout(500); g.screenshot(path=sys.argv[1]); b.close()
