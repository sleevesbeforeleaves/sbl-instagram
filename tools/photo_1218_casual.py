import sys,pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.as_uri()
H=f"""<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#2e7d32;font-family:Poppins,Arial;text-align:center;position:relative;overflow:hidden;color:#fff}}
div,img.a{{position:absolute;left:0;right:0}}
.brand{{top:22px;display:flex;align-items:center;justify-content:center;gap:18px;font-size:30px;font-weight:800}}
.brand img{{width:70px;height:70px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
.s{{top:116px;font-size:62px;font-weight:800;line-height:1.1}}
img.a{{top:370px;left:90px;width:900px;filter:drop-shadow(0 10px 20px rgba(0,0,0,.4))}}
.p{{top:880px;font-size:64px;font-weight:800;color:#ffe44d;line-height:1.1}}
.pill{{top:1075px;left:110px;right:110px;background:#fff;color:#1b3d1d;border-radius:44px;padding:12px 10px;font-size:30px;font-weight:800;line-height:1.25}}
.f{{top:1230px;font-size:28px;font-weight:600;color:#d8efd6}} .g{{top:1270px;font-size:38px;font-weight:800}}</style>
<div class=brand><img src="{R}/emblem.png">Sleeves Before Leaves</div>
<div class=s>Me, passing out snacks:<br>“It's just a casual deck,<br>relax.”</div>
<img class=a src="{R}/art/smug-nerd.svg">
<div class=p>The deck: not casual.<br>Everyone else: crying.</div>
<div class=pill>Crack packs, grab singles, then toss your list into our free decklist optimizer.</div>
<div class=f>Singles • Sealed • Graded</div><div class=g>sleevesbeforeleaves.com</div>"""
f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False,dir=str(pathlib.Path(__file__).parent)); f.write(H); f.close()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto(pathlib.Path(f.name).as_uri()); g.wait_for_timeout(600); g.screenshot(path=sys.argv[1]); b.close()
pathlib.Path(f.name).unlink()
