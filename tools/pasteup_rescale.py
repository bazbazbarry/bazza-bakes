"""Rescale props in an approved still as a RULES 17 paste-up (2 Jan prop audit). Each prop is lifted out whole (its halo wiped to flat
green above the counter, magenta below), scaled about its base on the counter, and set back, anchored by its base centre or its base
left edge, optionally nudged. Mock only: Gemini tidies.
  python3 tools/pasteup_rescale.py <src> <out> "x0,y0,x1,y1:scale:anchor[:dx]" ...   anchor = c (base centre) or l (base left edge)"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
src,out=sys.argv[1],sys.argv[2]
a=np.array(Image.open(src).convert('RGB')).astype(np.float32)
G=np.array([0,255,1],np.float32); M=np.array([255,1,255],np.float32)
def isbg(z): return ((z[...,1]>170)&(z[...,0]<120)&(z[...,2]<120))|((z[...,0]>200)&(z[...,2]>200)&(z[...,1]<100))
mag=isbg(a)&(a[...,0]>200); CT=int(np.median(np.argmax(mag,axis=0)[mag.any(0)]))
lifted=[]
for spec in sys.argv[3:]:
    p=spec.split(':'); x0,y0,x1,y1=map(int,p[0].split(',')); s=float(p[1]); anc=p[2]; dx=int(p[3]) if len(p)>3 else 0
    blk=a[y0:y1,x0:x1].copy(); keep=~isbg(blk)&(np.abs(blk-G).sum(2)>90)&(np.abs(blk-M).sum(2)>90)
    ys,xs=np.where(keep); bx0,by0,bx1,by1=xs.min(),ys.min(),xs.max()+1,ys.max()+1
    z=a[y0:y1,x0:x1]; rows=np.arange(y0,y1)[:,None].repeat(x1-x0,1); wipe=nd.binary_dilation(keep,iterations=4)
    z[wipe&(rows<CT)]=G; z[wipe&(rows>=CT)]=M
    im=Image.fromarray(np.dstack([blk,keep*255]).astype(np.uint8)[by0:by1,bx0:bx1],'RGBA'); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    base=y0+by1; cx=x0+(bx0+bx1)/2; left=x0+bx0
    ox=round(cx-im.width/2) if anc=='c' else round(left); lifted.append((im,ox+dx,base))
for im,ox,base in lifted:
    r=np.array(im).astype(np.float32); oy=round(base-r.shape[0]); al=r[...,3:]/255
    t=a[oy:oy+r.shape[0],ox:ox+r.shape[1]]; t[:]=t*(1-al)+r[...,:3]*al
Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(out,quality=95); print('counter at',CT,'saved',out)
