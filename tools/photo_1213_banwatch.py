import sys,pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.as_uri()
H=f"""<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#2e7d32;font-family:Poppins,Arial;text-align:center;position:relative;overflow:hidden;color:#fff}}
div,img.a{{position:absolute;left:0;right:0}}
.brand{{top:30px;display:flex;align-items:center;justify-content:center;gap:18px;font-size:34px;font-weight:800}}
.brand img{{width:80px;height:80px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
.s{{top:138px;font-size:62px;font-weight:800;line-height:1.22}}
img.a{{top:318px;left:60px;width:960px}}
.l{{top:828px;font-size:30px;font-weight:700;width:500px;white-space:nowrap;right:auto}}
.p{{top:905px;font-size:58px;font-weight:800;color:#ffe44d;line-height:1.22}}
.c{{top:1224px;font-size:34px;font-weight:700}} .f{{top:1278px;font-size:34px;font-weight:700}}</style>
<div class=brand><img src="{R}/emblem.png">Sleeves Before Leaves</div>
<div class=s>They might ban<br>Rhystic Study tomorrow.</div>
<img class=a src="{R}/art/ban-watch.svg">
<div class=l style="left:40px">Rhystic Study: sweating</div>
<div class=l style="left:545px">Jeweled Lotus: warming up</div>
<div class=p>So tonight I'm asking<br>"Did you pay the 1?"<br>four hundred times.<br>For old times' sake.</div>
<div class=c>Singles • Sealed • Graded</div><div class=f>sleevesbeforeleaves.com</div>"""
f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False); f.write(H); f.close()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto(pathlib.Path(f.name).as_uri()); g.wait_for_timeout(500); g.screenshot(path=sys.argv[1]); b.close()
