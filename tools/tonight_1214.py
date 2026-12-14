import base64,io,glob,pathlib,subprocess,sys
from PIL import Image,ImageOps
from playwright.sync_api import sync_playwright
sys.path.insert(0,'tools'); import music, wave
R=pathlib.Path('.').resolve(); U=pathlib.Path(glob.glob('/root/.claude/uploads/0184672e*')[0])
def photo(f,box):
    im=ImageOps.exif_transpose(Image.open(U/f)).convert('RGB'); w,h=im.size
    im=im.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h))); b=io.BytesIO(); im.save(b,'JPEG',quality=93)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
emb='data:image/png;base64,'+base64.b64encode((R/'tools/emblem.png').read_bytes()).decode()
S=[('slabs','a7b755e7-image.jpg',(0,.13,1,.73),'TWO PERFECT <span>10s</span>','One’s plotting something.<br>So is the guy in the hat.'),
('pokemon','1c37a7d0-image.jpg',(.01,.12,.99,.87),'THE <span>POKÉ PILE</span>','Mew, Lugia and Gengar walk in.<br>Your binder starts making room.'),
('onepiece','cd4e2ee4-image.jpg',(.05,0,.86,1),'CREW <span>ASSEMBLED</span>','So pretty your opponent will admire them<br>while losing.')]
def page(H,img,head,joke):
    tall=H==1920
    return f'''<meta charset=utf-8><style>*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:{H}px;overflow:hidden;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:{'110px 0 190px' if tall else '28px 0 26px'};font-family:Poppins,Arial;color:#fff;text-align:center;background:linear-gradient(#2f8437,#17461b)}}
.b{{display:flex;align-items:center;gap:16px;font-size:30px;font-weight:800}}.b img{{width:66px;height:66px;border-radius:50%;background:#fff}}
h1{{font-size:74px;font-weight:900;line-height:1.1;white-space:nowrap}}h1 span{{color:#ffd84d}}.p{{width:1020px;height:{1100 if tall else 850}px;display:flex;align-items:center;justify-content:center}}.p img{{max-width:100%;max-height:100%;border-radius:24px;box-shadow:0 14px 34px #0008}}
.j{{font-size:38px;font-weight:600;line-height:1.35}}.f{{font-size:30px;font-weight:800;color:#ffd84d}}</style>
<div class=b><img src="{emb}">Sleeves Before Leaves</div><h1>{head}</h1><div class=p><img src="{img}"></div><div class=j>{joke}</div><div class=f>Hitting the site tonight • sleevesbeforeleaves.com</div>'''
out=R/'posts/2026-12-14-tonight'; out.mkdir(exist_ok=True); tmp=pathlib.Path(sys.argv[1])
with sync_playwright() as p:
    br=p.chromium.launch()
    for H in (1350,1920):
        pg=br.new_page(viewport={'width':1080,'height':H})
        for i,(n,f,box,h,j) in enumerate(S,1):
            pg.set_content(page(H,photo(f,box),h,j)); pg.wait_for_timeout(400)
            assert pg.evaluate('document.body.scrollHeight')<=H
            pg.screenshot(path=str(out/f'{i:02d}-{n}.jpg' if H==1350 else tmp/f'v{i}.png'),**({'type':'jpeg','quality':92} if H==1350 else {}))
    br.close()
w=str(tmp/'m.wav'); music.make('chiptune',15,w)
args=['ffmpeg','-y','-loglevel','error']
for i in (1,2,3): args+=['-loop','1','-t','5','-i',str(tmp/f'v{i}.png')]
args+=['-i',w,'-filter_complex','[0][1][2]concat=n=3,fps=30,format=yuv420p[v]','-map','[v]','-map','3:a','-c:v','libx264','-c:a','aac','-shortest','-movflags','+faststart','videos/2026-12-14-tonight.mp4']
subprocess.run(args,check=True)
