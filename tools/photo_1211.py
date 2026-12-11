import sys
from playwright.sync_api import sync_playwright
H="""<!doctype html><html><head><meta charset=utf-8><style>
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1350px;font-family:'Poppins',Arial,sans-serif;background:#2e7d32;color:#fff;text-align:center;position:relative;overflow:hidden}
.brand{position:absolute;top:50px;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:20px}
.brand img{width:100px;height:100px;border-radius:50%;background:#fff;border:5px solid #fff;object-fit:cover}
.brand span{font-size:38px;font-weight:800}
.setup{position:absolute;top:195px;left:0;right:0;font-size:68px;line-height:1.12;font-weight:800;letter-spacing:-2px}
.setup small{display:block;font-size:46px;font-weight:600;color:#d8efd6;letter-spacing:0;margin-top:14px}
img.art{position:absolute;top:330px;left:90px;width:900px;filter:drop-shadow(0 10px 24px rgba(0,0,0,.35))}
.punch{position:absolute;top:850px;left:0;right:0;font-size:104px;line-height:1.02;font-weight:800;letter-spacing:-3px;color:#ffe44d}
.chips{position:absolute;top:1130px;left:0;right:0;font-size:42px;font-weight:700}
.offer{position:absolute;top:1190px;left:60px;right:60px;font-size:28px;color:#d8efd6;font-weight:600}
.foot{position:absolute;bottom:34px;left:0;right:0;font-size:38px;font-weight:700}
</style></head><body>
<div class=brand><img src="file:///home/claude/sbl-instagram/tools/emblem.png"><span>Sleeves Before Leaves</span></div>
<div class=setup>Your friend: "Nobody<br>beats my deck."<small>You, with a deck you dialed in:</small></div>
<img class=art src="file:///home/claude/sbl-instagram/tools/art/smug-nerd.svg">
<div class=punch>Resistance<br>is futile.</div>
<div class=chips>Singles • Sealed • Graded</div>
<div class=offer>Sell us cards: 70% in store credit (vs 65% cash) on $3+ cards.<br>Final offer depends on condition.</div>
<div class=foot>sleevesbeforeleaves.com</div>
</body></html>"""
open('/tmp/p.html','w').write(H)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350}); pg.goto('file:///tmp/p.html'); pg.wait_for_timeout(400)
    pg.screenshot(path=sys.argv[1]); b.close()
