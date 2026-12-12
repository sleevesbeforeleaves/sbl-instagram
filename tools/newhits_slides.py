import pathlib
from playwright.sync_api import sync_playwright
C=pathlib.Path('.').resolve().as_uri(); T='file:///home/claude/sbl-instagram/tools'
CSS=f"""<!doctype html><meta charset=utf-8><style>*{{box-sizing:border-box;margin:0}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Poppins,Arial;color:#fff;text-align:center;background:radial-gradient(circle at 50% 45%,#3f9a45,#2e7d32 45%,#17461b)}}
div,.a{{position:absolute}} .f{{left:0;right:0}} img.a{{filter:drop-shadow(0 16px 26px rgba(0,0,0,.5))}}
.brand{{top:30px;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:18px;font-size:32px;font-weight:800}}
.brand img{{width:76px;height:76px;border-radius:50%;background:#fff;border:4px solid #fff;object-fit:cover}}
.y{{color:#ffe44d}}</style>
<div class=brand><img src="{T}/emblem.png">Sleeves Before Leaves</div>"""
def cover():
    h=CSS+"""<div class=f style="top:122px;font-size:96px;font-weight:800;line-height:1.02;letter-spacing:-3px">NEW HITS<br><span class=y>DROP TOMORROW</span></div>
<div class=f style="top:338px;font-size:38px;font-weight:600">Fresh from a collection we bought today</div>"""
    for n,x,y,w,r in [('vivi',70,450,290,-5),('pikachu',395,425,290,0),('reiju',720,450,290,5),
                      ('lilith',40,878,196,-6),('eevee',242,902,196,-3),('allsunday',442,912,196,0),('kaku',642,902,196,3),('bonkurei',844,878,196,6)]:
        h+=f'<img class=a src="{C}/{n}.png" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg)">'
    return h+"""<div class="f y" style="top:1220px;font-size:44px;font-weight:800">Get ready for ultimate swag 😎</div>
<div class=f style="top:1288px;font-size:28px;font-weight:700">Singles • Sealed • Graded • sleevesbeforeleaves.com</div>"""
def slide(n,title,sub,slab):
    w,top=(590,132) if slab else (720,135)
    return CSS+f"""<img class=a src="{C}/{n}.png" style="left:{(1080-w)//2}px;top:{top}px;width:{w}px">
<div class=f style="top:1164px;font-size:50px;font-weight:800">{title}</div>
<div class=f style="top:1232px;font-size:32px;font-weight:600;color:#d8efd6">{sub}</div>
<div class="f y" style="top:1290px;font-size:28px;font-weight:800">Dropping tomorrow • sleevesbeforeleaves.com</div>"""
S=[('vivi','Nefeltari Vivi','One Piece OP04 alternate art • PSA 10',1),('pikachu','Yu Nagaba Pikachu','Japanese promo 208/S-P • PSA 10',1),
('reiju','Vinsmoke Reiju','One Piece OP12 alternate art • PSA 10',1),('lilith','Lilith SP','One Piece OP13-113',0),('eevee','Eevee','Pokémon illustration rare 114/103',0),
('allsunday','Ms. All Sunday','One Piece leader OP18-041',0),('kaku','Kaku','One Piece OP18-099',0),('bonkurei','Mr.2 Bon Kurei','One Piece OP18-049',0)]
out=pathlib.Path('/home/claude/sbl-instagram/posts/2026-12-13-newhits'); out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
    for i,h in enumerate([cover()]+[slide(*x) for x in S]):
        pathlib.Path('p.html').write_text(h); pg.goto(C+'/p.html'); pg.wait_for_timeout(500)
        pg.screenshot(path=str(out/f'{i:02d}-{(["cover"]+[x[0] for x in S])[i]}.jpg'),type='jpeg',quality=92)
    b.close()
