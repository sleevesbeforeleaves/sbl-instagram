import cv2,numpy as np,pathlib
from PIL import Image,ImageOps,ImageDraw,ImageFilter
exec(open('q.py').read())
for n,(f,w,q,s) in Q.items():
    im=np.array(ImageOps.exif_transpose(Image.open(U+f+'-image.jpg')).convert('RGB'))
    src=np.float32(q)*(im.shape[1]/w)
    W,H=(900,1520) if s else (900,1257)
    out=cv2.warpPerspective(im,cv2.getPerspectiveTransform(src,np.float32([[0,0],[W,0],[W,H],[0,H]])),(W,H),flags=cv2.INTER_LANCZOS4)
    a=out.astype(np.float32)
    # same gentle warm-cast correction and exposure lift for every photo
    a*=np.array([0.955,1.0,1.08])
    retake=n in ('vivi','pikachu','reiju')
    a=255*(np.clip(a,0,255)/255)**(1.12 if retake else 0.92)
    if retake: a=(a-128)*1.06+128
    # even out the shadow toward the bottom, gently
    a*=(1+(0 if retake else 0.10)*np.clip((np.linspace(0,1,H)-0.45)/0.55,0,1))[:,None,None]
    a=np.clip(a,0,255).astype(np.uint8)
    a=cv2.addWeighted(a,1.3,cv2.GaussianBlur(a,(0,0),1.6),-0.3,0)
    c=Image.fromarray(a).convert('RGBA')
    m=Image.new('L',(W*2,H*2),0); ImageDraw.Draw(m).rounded_rectangle([0,0,W*2-1,H*2-1],90 if s else 84,fill=255)
    c.putalpha(m.resize((W,H),Image.LANCZOS)); c.save(n+'.png')
