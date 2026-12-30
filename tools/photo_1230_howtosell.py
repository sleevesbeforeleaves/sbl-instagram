import sys,pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.as_uri()
H=f"""<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#2e7d32;font-family:Poppins,Arial;text-align:center;position:relative;overflow:hidden;color:#fff}}
.abs{{position:absolute;left:0;right:0}}
.brand{{top:22px;display:flex;align-items:center;justify-content:center;gap:18px;font-size:30px;font-weight:800}}
.brand img{{width:70px;height:70px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
.h{{top:112px;font-size:66px;font-weight:900;line-height:1.05}}
.hs{{top:262px;font-size:32px;font-weight:700;color:#ffe44d;line-height:1.2}}
.steps{{top:360px;left:70px;right:70px;display:flex;flex-direction:column;gap:20px}}
.st{{display:flex;align-items:center;gap:24px;background:#fff;color:#1b3d1d;border-radius:28px;padding:20px 28px;text-align:left}}
.n{{flex:0 0 78px;height:78px;border-radius:50%;background:#2e7d32;color:#ffe44d;font-size:46px;font-weight:900;display:flex;align-items:center;justify-content:center}}
.t b{{display:block;font-size:34px;font-weight:900;line-height:1.1}}
.t span{{display:block;font-size:24px;font-weight:600;line-height:1.25;margin-top:4px;color:#33553a}}
.pay{{top:945px;font-size:30px;font-weight:800;line-height:1.25;padding:0 70px}}
.pay em{{font-style:normal;color:#ffe44d}}
.c{{top:1085px;font-size:36px;line-height:1.15;font-weight:900;color:#ffe44d;padding:0 60px}}
.f{{top:1222px;font-size:28px;font-weight:600;color:#d8efd6}} .g{{top:1262px;font-size:38px;font-weight:800}}</style>
<div class="abs brand"><img src="{R}/emblem.png">Sleeves Before Leaves</div>
<div class="abs h">How selling<br>to us works</div>
<div class="abs hs">Easier than shuffling a 100-card Commander deck.</div>
<div class="abs steps">
 <div class=st><div class=n>1</div><div class=t><b>Tell us what you've got</b><span>Fill out the sell page at sleevesbeforeleaves.com</span></div></div>
 <div class=st><div class=n>2</div><div class=t><b>Get our offer first</b><span>Please wait for it before you ship anything.</span></div></div>
 <div class=st><div class=n>3</div><div class=t><b>Ship us your cards</b><span>USPS only (our address is a PO box).</span></div></div>
 <div class=st><div class=n>4</div><div class=t><b>Get paid within 3 days</b><span>of us receiving them: PayPal, Venmo, Cash App, Zelle or store credit.</span></div></div>
</div>
<div class="abs pay">Cards worth $5+ and collections: <em>65% of market in cash</em> or <em>70% in store credit</em>. Bulk rates vary by game. Final offer depends on condition.</div>
<div class="abs c">Then spend that store credit making your friends cry at game night.</div>
<div class="abs f">Singles • Sealed • Graded</div><div class="abs g">sleevesbeforeleaves.com</div>"""
f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False,dir=str(pathlib.Path(__file__).parent)); f.write(H); f.close()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto(pathlib.Path(f.name).as_uri()); g.wait_for_timeout(600)
    print(g.evaluate("document.body.scrollHeight"), g.evaluate("[...document.querySelectorAll('.abs')].map(e=>e.className+':'+Math.round(e.getBoundingClientRect().top)+'-'+Math.round(e.getBoundingClientRect().bottom)).join(' | ')"))
    g.screenshot(path=sys.argv[1]); b.close()
pathlib.Path(f.name).unlink()
