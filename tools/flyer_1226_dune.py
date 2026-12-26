import base64,pathlib
from playwright.sync_api import sync_playwright
R=pathlib.Path('/home/claude/sbl-instagram'); I=pathlib.Path('/home/claude/flyimg')
def uri(p,m='image/jpeg'): return f'data:{m};base64,'+base64.b64encode(pathlib.Path(p).read_bytes()).decode()
hero=("Shai-Hulud","$28.99","Drops in and eats every artifact on the table. Sorry, friends.",I/'shai_s.jpg')
items=[("Harkonnen Spice Harvester","$44.99","Attacks, mills, then hands you free lands. Rude.",I/'hark_s.jpg'),
("Treasure Token","$27.99","Free mana in your pocket. Ramp now, gloat later.",I/'treas_s.jpg'),
("Thumper","$15.95","Skip the mana cost. Slam your biggest creature.",I/'thump_s.jpg')]
cards=''.join(f'<div class="c"><img src="{uri(p)}"><b>{n}</b><span class="t">{t}</span><em>{pr}</em><i>{j}</i></div>' for (n,pr,j,p),t in zip(items,['HALO FOIL','HALO FOIL','FOIL']))
html=f'''<meta charset="utf-8"><style>
body{{margin:0;width:1080px;height:1350px;background:linear-gradient(#e9b867,#b8742f 55%,#6e3d16);font-family:Poppins,'DejaVu Sans',sans-serif;color:#fff;text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:26px 0 22px;box-sizing:border-box}}
.top{{display:flex;align-items:center;gap:22px}} .top img{{width:110px;border-radius:16px;background:#f7f4e8}} .k{{font-size:27px;font-weight:800;letter-spacing:5px;color:#3a1f08;text-align:left}}
h1{{font-size:70px;line-height:1;margin:0;font-weight:900;color:#2a1405;text-shadow:0 3px 0 #f6d9a0}} h2{{margin:0;font-size:36px;color:#fff;font-weight:800;text-shadow:0 2px 6px #5a2e0c}}
.hero{{width:990px;display:flex;gap:28px;align-items:center;background:#fffaf0;color:#2a1405;border-radius:24px;padding:20px 26px;box-sizing:border-box;border-left:16px solid #ffd84d;text-align:left}}
.hero img{{width:205px;border-radius:14px;box-shadow:0 6px 18px #0006}} .hero .g{{font-size:20px;font-weight:800;color:#a2561a;letter-spacing:3px}} .hero b{{display:block;font-size:50px;line-height:1.1}} .hero i{{display:block;font-size:30px;color:#5b4632;margin:10px 0}} .hero em{{font-style:normal;font-size:54px;font-weight:900;color:#2e7d32}}
.row{{width:990px;display:flex;gap:18px}} .c{{flex:1;background:#fffaf0;color:#2a1405;border-radius:20px;padding:14px 14px 16px;display:flex;flex-direction:column;align-items:center;gap:6px}}
.c img{{width:165px;border-radius:12px;box-shadow:0 4px 12px #0005}} .c b{{font-size:23px;line-height:1.2}} .c .t{{font-size:16px;font-weight:800;letter-spacing:3px;color:#a2561a}} .c em{{font-style:normal;font-size:36px;font-weight:900;color:#2e7d32}} .c i{{font-size:20px;color:#5b4632;line-height:1.3}}
.ft{{font-size:27px;line-height:1.55;color:#fff}} .ft b{{display:block;font-size:42px}} .s{{font-size:19px;color:#f3dcc0}}
</style><body>
<div class="top"><img src="{uri(R/'tools/emblem.png','image/png')}"><div class="k">NEW SECRET LAIR<br>ARRIVALS</div></div>
<h1>THE WORM<br>HAS ARRIVED</h1>
<h2>Fresh Dune Secret Lair singles, in stock now</h2>
<div class="hero"><img src="{uri(hero[3])}"><div><div class="g">DESERTS OF ARRAKIS</div><b>{hero[0]}</b><i>{hero[2]}</i><em>{hero[1]}</em></div></div>
<div class="row">{cards}</div>
<div class="ft">Singles • Sealed • Graded • Free shipping over $500<b>sleevesbeforeleaves.com</b><div class="s">Prices and stock as of Dec 26, 2026. They can change.</div></div>
</body>'''
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350}); pg.set_content(html); pg.wait_for_timeout(400)
    print(pg.evaluate('document.body.scrollHeight')); pg.screenshot(path=str(R/'posts/2026-12-26-dune-arrivals.png')); b.close()
