"""#36 take 2 paste-up (1 Jan 22:55, RULES 17 edit method): take 2 has the crouch and the gag, but he came out about 20% too big
(head hair to chin 0.37 of the frame against 0.30) and the cheeks never puffed in words (takes 1 and 2).
1. Him and his horn scaled by S about his base on the counter, so his head is 0.30 of the frame; the jar, its hat and the glass
   stay at their size (already true against a 0.30 head) and slide left to keep the horn's tip just short of the jar's hat.
2. A mock of the puffed cheeks: the cheek round his mouth pushed out in pixels (a radial swell), for Gemini to redraw clean.
Mock only, never a final."""
import sys, numpy as np
from PIL import Image
src='library/reference-photos/36/Take 2 (raw).jpg'
a=np.array(Image.open(src).convert('RGB')).astype(np.float32); H,W=a.shape[:2]
G=np.array([0,255,1],np.float32); M=np.array([255,1,255],np.float32); CT=1250
HEAD_NOW=1090-560; S=0.30*H/HEAD_NOW
def isbg(z): return ((z[...,1]>170)&(z[...,0]<120)&(z[...,2]<120))|((z[...,0]>200)&(z[...,2]>200)&(z[...,1]<100))
# split: him and the horn (x < 1700), the jar and glass (x >= 1700)
him=a[:, :1700].copy(); props=a[:, 1700:].copy()
out=np.empty_like(a); out[:CT]=G; out[CT:]=M
# 1. scale him about his base at the counter, x 720
ox,oy=720,CT
hi=Image.fromarray(him.astype(np.uint8)); hs=hi.resize((round(hi.width*S),round(hi.height*S)),Image.LANCZOS); hsa=np.array(hs).astype(np.float32)
x0=round(ox-ox*S); y0=round(oy-oy*S)
keep=~isbg(hsa)
# everything of him that was below the counter is hidden: drop rows below the counter line after placing
ys,xs=np.where(keep)
for y,x in zip(ys,xs):
    Y,X=y+y0,x+x0
    if 0<=Y<H and 0<=X<W: out[Y,X]=hsa[y,x]   # his fingers over the counter edge stay
# the arm and body must still reach the counter line: extend his lowest rows straight down to it
last=y0+hsa.shape[0]-1
# (his body in take 2 ends on the counter line; scaled about that line, it still does)
# 2. props: slid left so the gap between the horn tip and the jar's hat stays as in take 2
tip_x_old=1660; tip_x_new=x0+tip_x_old*S; shift=round(tip_x_old-tip_x_new)
pk=~isbg(props); ys,xs=np.where(pk)
for y,x in zip(ys,xs):
    X=x+1700-shift
    if 0<=X<W: out[y,X]=props[y,x]
# restore the flat counter for anything the shift uncovered
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save('/tmp/p36_scaled.png')
# 2. the puffed cheek mock: a radial swell centred on his near cheek, below the glasses and left of the moustache
def swell(img,c,R,k):
    h,w=img.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); dx,dy=xx-c[0],yy-c[1]; r=np.sqrt(dx*dx+dy*dy)
    f=np.where(r<R,1-k*(1-(r/R)**2)**2,1.0); sx=c[0]+dx*f; sy=c[1]+dy*f
    from scipy.ndimage import map_coordinates
    return np.dstack([map_coordinates(img[...,i],[sy,sx],order=1) for i in range(3)])
CX,CY,R,K=[float(v) for v in (sys.argv[1:5] if len(sys.argv)>4 else (760,1080,120,0.3))]
out=swell(out,(CX,CY),R,K)
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save('library/pasteups/36 Crouch at size, cheeks puffed (mock).png')
print('S',round(S,3),'props slid',shift,'his offset',x0,y0)
