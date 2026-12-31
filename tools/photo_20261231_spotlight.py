# Real card spotlight 2026-12-31: 2020 Pokemon SWSH Charizard V #019 Darkness Ablaze PSA 10
# Usage: python3 tools/photo_20261231_spotlight.py posts/2026-12-31-spotlight.png
import sys,pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.as_uri()
H=f"""<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#2e7d32;font-family:Poppins,Arial;text-align:center;position:relative;overflow:hidden;color:#fff}}
.abs{{position:absolute;left:0;right:0}}
.brand{{top:22px;display:flex;align-items:center;justify-content:center;gap:18px;font-size:30px;font-weight:800}}
.brand img{{width:70px;height:70px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
.tag{{top:110px;font-size:26px;font-weight:800;letter-spacing:6px;color:#ffe44d}}
.h{{top:152px;font-size:52px;font-weight:900;line-height:1.1;padding:0 60px}}
.ph{{top:300px;height:600px;display:flex;justify-content:center}}
.ph img{{height:600px;width:auto;max-width:900px;object-fit:contain;border-radius:18px;box-shadow:0 22px 50px rgba(0,0,0,.45)}}
.name{{top:925px;font-size:30px;font-weight:800;line-height:1.25;padding:0 80px}}
.price{{top:1012px;font-size:64px;font-weight:900;color:#ffe44d}}
.c{{top:1108px;font-size:32px;line-height:1.2;font-weight:800;padding:0 70px}}
.f{{top:1205px;font-size:28px;font-weight:600;color:#d8efd6}} .g{{top:1243px;font-size:38px;font-weight:800}}
.d{{top:1306px;font-size:20px;font-weight:500;color:#cfe8cd}}</style>
<div class="abs brand"><img src="{R}/emblem.png">Sleeves Before Leaves</div>
<div class="abs tag">REAL CARD SPOTLIGHT</div>
<div class="abs h">My New Year's resolution:<br>keep one thing in perfect condition.</div>
<div class="abs ph"><img src="{R}/photos/spotlight_20261231_charizard_psa10.jpg"></div>
<div class="abs name">2020 POKEMON SWSH CHARIZARD V #019 DARKNESS ABLAZE HOLO GEM MINT - PSA 10</div>
<div class="abs price">$209.99</div>
<div class="abs c">Gem Mint 10 and locked in a slab.<br>Way easier to keep than a resolution.</div>
<div class="abs f">Singles • Sealed • Graded</div><div class="abs g">sleevesbeforeleaves.com</div>
<div class="abs d">Price and stock as of Dec 31, 2026. They can change.</div>"""
f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False,dir=str(pathlib.Path(__file__).parent)); f.write(H); f.close()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto(pathlib.Path(f.name).as_uri()); g.wait_for_timeout(800)
    print(g.evaluate("document.body.scrollHeight"), g.evaluate("[...document.querySelectorAll('.abs')].map(e=>e.className+':'+Math.round(e.getBoundingClientRect().top)+'-'+Math.round(e.getBoundingClientRect().bottom)).join(' | ')"))
    g.screenshot(path=sys.argv[1]); b.close()
pathlib.Path(f.name).unlink()
