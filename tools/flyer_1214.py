import base64,pathlib
from playwright.sync_api import sync_playwright
R=pathlib.Path('/home/claude/sbl-instagram')
def uri(p,m): return f'data:{m};base64,'+base64.b64encode((R/p).read_bytes()).decode()
items=[("POKÉMON • GRADED","2021 Pokemon Japanese Yu Nagaba Pikachu 208/S-P Promo PSA 10","$269.99","Finally, someone on your shelf who has it all together."),
("LORCANA • SEALED","Disney Lorcana: Wilds Unknown Booster Box","$244.50","Open a whole box and call it “research.”"),
("MAGIC • SEALED","Phyrexia: All Will Be One - Set Booster Display","$338.51","Crack packs with friends. Stay friends until the good pull."),
("GUNDAM • SEALED","Phantom Aria Display Box","$120.99","Build giant robots. Watch your friend suddenly leave.")]
items.sort(key=lambda i:-float(i[2][1:]))
rows=''.join(f'<div class="it"><div><span class="g">{g}</span><b>{n}</b><i>{j}</i></div><em>{p}</em></div>' for g,n,p,j in items)
html=f'''<meta charset="utf-8"><style>
body{{margin:0;width:1080px;height:1350px;background:linear-gradient(#2f8437,#1d5a24);font-family:Poppins,'DejaVu Sans',sans-serif;color:#fff;text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:28px 0;box-sizing:border-box}}
.top{{display:flex;align-items:center;gap:24px}} .top img{{width:110px;border-radius:18px;background:#f7f4e8}} .k{{font-size:30px;font-weight:700;letter-spacing:5px;color:#d9f2c4;text-align:left}}
h1{{font-size:84px;line-height:1.02;margin:0;font-weight:900}} h2{{margin:0;font-size:46px;color:#ffd84d;font-weight:800;line-height:1.2}}
.list{{width:990px;display:flex;flex-direction:column;gap:18px}}
.it{{background:#fff;color:#1d2a1d;border-radius:20px;padding:18px 28px;display:flex;justify-content:space-between;align-items:center;text-align:left;border-left:14px solid #ffd84d;gap:20px}}
.it .g{{display:block;font-size:19px;font-weight:800;color:#2e7d32;letter-spacing:3px}} .it b{{display:block;font-size:31px;line-height:1.25}} .it i{{font-size:25px;color:#555}} em{{font-style:normal;font-size:40px;font-weight:900;color:#2e7d32;white-space:nowrap}}
.more{{font-size:30px;font-weight:700}} .ft{{font-size:30px;line-height:1.6}} .ft b{{display:block;font-size:44px}} .s{{font-size:20px;color:#cfe8c6}}
</style><body>
<div class="top"><img src="{uri('tools/emblem.png','image/png')}"><div class="k">THIS WEEK'S<br>NEW ARRIVALS</div></div>
<h1>FRESH LOOT.<br>ZERO CHILL.</h1>
<h2>Crack packs. Crush friends.<br>Stay fabulous.</h2>
<div class="list">{rows}</div>
<div class="more">…plus new singles. Your rivals have been warned.</div>
<div class="ft">Singles • Sealed • Graded • Free shipping over $50<b>sleevesbeforeleaves.com</b><div class="s">Prices and stock as of Dec 14, 2026. They can change.</div></div>
</body>'''
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350}); pg.set_content(html); pg.wait_for_timeout(300)
    print(pg.evaluate('document.body.scrollHeight')); pg.screenshot(path=str(R/'posts/2026-12-14-new-arrivals.png')); b.close()
