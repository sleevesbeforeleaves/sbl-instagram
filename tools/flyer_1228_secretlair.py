import base64,json,pathlib
from playwright.sync_api import sync_playwright
R=pathlib.Path('/home/claude/sbl-instagram'); I=pathlib.Path('/home/claude/flyimg28')
S=json.load(open(I/'sel.json'))
def uri(p,m='image/jpeg'): return f'data:{m};base64,'+base64.b64encode(pathlib.Path(p).read_bytes()).decode()
def nm(t):
    t=t.split(' Secret Lair')[0].replace(' FOIL',''); return t
def tag(t): return 'FOIL' if ' FOIL' in t else 'NON-FOIL'
def tile(x,sold):
    return f'''<div class="c{' sold' if sold else ''}"><div class="im"><img src="{uri(I/x['file'])}">{'<div class="stamp">SOLD</div>' if sold else ''}</div><b>{nm(x['title'])}</b><span class="t">{tag(x['title'])}</span><em>${float(x['price']):.2f}</em></div>'''
h=S['hero'][0]
row1=''.join(tile(x,True) for x in S['sold']); row2=''.join(tile(x,False) for x in S['stock'])
html=f'''<meta charset="utf-8"><style>
body{{margin:0;width:1080px;height:1350px;background:#2e7d32;font-family:Poppins,'DejaVu Sans',sans-serif;color:#fff;text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:22px 0 18px;box-sizing:border-box}}
.top{{display:flex;align-items:center;gap:18px;font-size:30px;font-weight:800}} .top img{{width:72px;height:72px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
h1{{font-size:60px;line-height:1.02;margin:0;font-weight:900}} h1 span{{color:#ffe44d}} h2{{margin:0;font-size:31px;font-weight:700;color:#d8efd6}}
.hero{{width:990px;display:flex;gap:26px;align-items:center;background:#fff;color:#1b3d1d;border-radius:24px;padding:14px 24px;box-sizing:border-box;border-left:16px solid #ffe44d;text-align:left}}
.hero img{{width:120px;height:120px;object-fit:contain;border-radius:12px}} .hero .g{{font-size:19px;font-weight:800;color:#2e7d32;letter-spacing:3px}} .hero b{{display:block;font-size:34px;line-height:1.1}} .hero em{{font-style:normal;font-size:44px;font-weight:900;color:#2e7d32}}
.row{{width:1000px;display:flex;gap:12px}} .c{{flex:1;background:#fff;color:#1b3d1d;border-radius:18px;padding:10px 8px 12px;display:flex;flex-direction:column;align-items:center;gap:3px}}
.im{{position:relative;width:172px;height:240px;border-radius:10px;overflow:hidden;box-shadow:0 4px 10px #0004}} .im img{{width:100%;height:100%;object-fit:cover}}
.c b{{font-size:21px;line-height:1.15;min-height:48px;display:flex;align-items:center}} .c .t{{font-size:15px;font-weight:800;letter-spacing:3px;color:#2e7d32}} .c em{{font-style:normal;font-size:32px;font-weight:900;color:#1b3d1d}}
.sold .im img{{filter:grayscale(1) brightness(.6)}} .sold em{{text-decoration:line-through;color:#999}} .sold b{{color:#777}}
.stamp{{position:absolute;left:-10px;right:-10px;top:85px;transform:rotate(-18deg);background:#d32f2f;color:#fff;font-size:58px;font-weight:900;letter-spacing:6px;padding:2px 0;border:5px solid #fff;box-shadow:0 4px 12px #0007}}
.ft{{font-size:25px;line-height:1.4}} .ft b{{display:block;font-size:40px}} .s{{font-size:18px;color:#d8efd6}}
</style><body>
<div class="top"><img src="{uri(R/'tools/emblem.png','image/png')}">Sleeves Before Leaves</div>
<h1>FRESH SECRET LAIR<br><span>ALREADY SELLING OUT</span></h1>
<h2>New in stock. The SOLD ones are gone. Grab the rest!</h2>
<div class="hero"><img src="{uri(I/h['file'])}"><div><div class="g">SEALED, 1 IN STOCK</div><b>Secret Lair: Reality Fracture</b><em>${float(h['price']):.2f}</em></div></div>
<div class="row">{row1}</div><div class="row">{row2}</div>
<div class="ft">Singles • Sealed • Graded • Free shipping over $500<b>sleevesbeforeleaves.com</b><div class="s">Prices and stock as of Dec 28, 2026. They can change.</div></div>
</body>'''
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350}); pg.set_content(html); pg.wait_for_timeout(500)
    print(pg.evaluate('document.body.scrollHeight')); pg.screenshot(path=str(R/'posts/2026-12-28-secretlair-arrivals.png')); b.close()
