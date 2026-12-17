import sys,pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.as_uri()
H=f"""<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#2e7d32;font-family:Poppins,Arial;text-align:center;position:relative;overflow:hidden;color:#fff}}
div,img.a{{position:absolute;left:0;right:0}}
.brand{{top:24px;display:flex;align-items:center;justify-content:center;gap:18px;font-size:32px;font-weight:800}}
.brand img{{width:76px;height:76px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
.s1{{top:120px;font-size:46px;font-weight:700;color:#d8efd6}}
.s2{{top:176px;font-size:70px;font-weight:800;line-height:1.1}}
img.a{{top:350px;left:260px;width:560px}}
.p{{top:830px;font-size:92px;font-weight:800;color:#ffe44d;line-height:1.05}}
.pill{{top:1050px;left:140px;right:140px;background:#ffe44d;color:#1b3d1d;border-radius:50px;padding:12px;font-size:40px;font-weight:800}}
.o{{top:1140px;font-size:29px;font-weight:700;line-height:1.35}}
.o small{{font-size:24px;font-weight:500;color:#d8efd6}}
.f{{top:1258px;font-size:26px;font-weight:600;color:#d8efd6}} .g{{top:1292px;font-size:34px;font-weight:800}}</style>
<div class=brand><img src="{R}/emblem.png">Sleeves Before Leaves</div>
<div class=s1>Me, every Sunday:</div>
<div class=s2>“I’ll sort my bulk<br>this weekend.”</div>
<img class=a src="{R}/art/closet-pile.svg">
<div class=p>Narrator:<br>He did not.</div>
<div class=pill>Sell us the pile instead.</div>
<div class=o>Bulk under $5: $7 per 1,000 in store credit ($6 cash)<br>$5+ cards &amp; collections: 70% credit vs 65% cash<br><small>Final offer depends on condition.</small></div>
<div class=f>Singles • Sealed • Graded</div><div class=g>sleevesbeforeleaves.com</div>"""
f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False,dir=str(pathlib.Path(__file__).parent)); f.write(H); f.close()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto(pathlib.Path(f.name).as_uri()); g.wait_for_timeout(500); g.screenshot(path=sys.argv[1]); b.close()
pathlib.Path(f.name).unlink()
