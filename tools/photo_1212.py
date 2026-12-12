import sys, pathlib, tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.as_uri()
H=f"""<!doctype html><html><head><meta charset=utf-8><style>
*{{box-sizing:border-box;margin:0}}
body{{width:1080px;height:1350px;font-family:'Poppins',Arial,sans-serif;background:#2e7d32;color:#fff;text-align:center;position:relative;overflow:hidden}}
div,img{{position:absolute;left:0;right:0}}
.brand{{top:34px;display:flex;align-items:center;justify-content:center;gap:20px}}
.brand img{{position:static;width:90px;height:90px;border-radius:50%;background:#fff;border:5px solid #fff;object-fit:cover}}
.brand span{{font-size:36px;font-weight:800}}
.setup{{top:148px;font-size:54px;line-height:1.18;font-weight:800;letter-spacing:-1px}}
img.art{{top:295px;left:90px;width:900px;filter:drop-shadow(0 10px 24px rgba(0,0,0,.35))}}
.punch{{top:822px;font-size:108px;line-height:1;font-weight:800;letter-spacing:-3px;color:#ffe44d}}
.sub{{top:1045px;font-size:40px;font-weight:700}}
.box{{top:1112px;left:50px;right:50px;background:rgba(0,0,0,.24);border-radius:22px;padding:14px 10px;font-size:26px;line-height:1.38;font-weight:600;color:#e6f5e4}}
.chips{{top:1248px;font-size:34px;font-weight:700}}
.foot{{top:1298px;font-size:34px;font-weight:800;color:#ffe44d}}
</style></head><body>
<div class=brand><img src="{R}/emblem.png"><span>Sleeves Before Leaves</span></div>
<div class=setup>Me, running to mail my cards<br>before I even got an offer:</div>
<img class=art src="{R}/art/mailbox-wizard.svg">
<div class=punch>YOU SHALL<br>NOT SHIP!</div>
<div class=sub>Get our offer first. THEN ship it (USPS).</div>
<div class=box>Cards under $5: $7 per 1,000 in store credit, or $6 cash<br>$5+ cards and collections: 70% of market in credit, or 65% cash<br>Final offer depends on condition.</div>
<div class=chips>Singles • Sealed • Graded</div>
<div class=foot>sleevesbeforeleaves.com</div>
</body></html>"""
with tempfile.NamedTemporaryFile('w',suffix='.html',delete=False) as f: f.write(H)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350}); pg.goto(pathlib.Path(f.name).as_uri()); pg.wait_for_timeout(500)
    pg.screenshot(path=sys.argv[1]); b.close()
