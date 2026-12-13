import sys,pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.as_uri()
H=f"""<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#2e7d32;font-family:Poppins,Arial;text-align:center;position:relative;overflow:hidden;color:#fff}}
div,img.a{{position:absolute;left:0;right:0}}
.brand{{top:34px;display:flex;align-items:center;justify-content:center;gap:18px;font-size:34px;font-weight:800}}
.brand img{{width:84px;height:84px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
.s{{top:156px;font-size:70px;font-weight:800;line-height:1.22}}
img.a{{top:446px;left:80px;width:920px}}
.p{{top:1000px;font-size:74px;font-weight:800;color:#ffe44d;line-height:1.18}}
.c{{top:1214px;font-size:36px;font-weight:700}} .f{{top:1274px;font-size:36px;font-weight:700}}</style>
<div class=brand><img src="{R}/emblem.png">Sleeves Before Leaves</div>
<div class=s>I shuffled for<br>ten whole minutes.<br>Drew seven lands.</div>
<img class=a src="{R}/art/farmer-card.svg">
<div class=p>My deck doesn't fight<br>anymore. It farms.</div>
<div class=c>Singles • Sealed • Graded</div><div class=f>sleevesbeforeleaves.com</div>"""
f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False); f.write(H); f.close()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto(pathlib.Path(f.name).as_uri()); g.wait_for_timeout(500); g.screenshot(path=sys.argv[1]); b.close()
