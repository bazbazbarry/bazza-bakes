"""Finish #24 Chess against himself (take 15, Baz approved 31 Dec 11:10).
1. Bowl to 1.15 times his head height wide (approved stills: #22 1.06, #21 1.24), about the middle of its base.
2. Far lens: the green showing through it past his cheek filled white.
3. The navy line Gemini draws along the counter top removed on bare counter.
4. Variant B only: his open eye's pupil moved down into the lower corner, so he looks at the board, not the knight (Baz).
Writes library/approved-scenes/Chess against himself (A eye as drawn).png and (B eye on the board).png, plus app cut-outs in build/24/."""
import os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=sys.argv[1]
tmp='/tmp/f24_bowl.png'
subprocess.run([sys.executable,os.path.join(KIT,'tools/resize_prop.py'),SRC,tmp,'--box','110,460,410,700','--scale',str(round(1.15/1.37,3))],check=True)
A=np.asarray(Image.open(tmp).convert('RGB')).astype(int); H,W,_=A.shape
r,g,b=A[...,0],A[...,1],A[...,2]; grn=(g>180)&(r<120)&(b<120); mag=(r>200)&(g<100)&(b>200)
CT=int(np.argmax(mag[:,W-5]))
# 2. green (loosely: any green-tinted pixel) not joined to the open background, in his head and hand area: see-through lens
# and specks inside the knight. Each hole takes the colour of what surrounds it (white in a lens, navy in the knight).
gl=(g>r+40)&(g>b+40)
lab,n=ndimage.label(gl); bg=lab[5,5]; yy,xx=np.mgrid[0:H,0:W]
area=(xx>740)&(xx<1020)&(yy>380)&(yy<540)
filled=0
for i in np.unique(lab[area&gl&(lab!=bg)]):
    comp=lab==i
    if not (comp&~area).any() and comp.sum()<4000:
        ring=ndimage.binary_dilation(comp,iterations=2)&~gl
        col=np.median(A[ring],axis=0) if ring.any() else [255,255,255]
        lens=np.where(comp)[1].mean()>822   # right of the knight: the far lens, always white
        A[comp]=[255,255,255] if (lens or col.mean()>140) else [28,33,70]; filled+=int(comp.sum())
print('holes filled',filled)
# 3. counter-top line on bare counter: dark pixels in the band, with green above and magenta below
for x in range(W):
    col=A[CT-8:CT+8,x]; above=grn[CT-10,x]; below=mag[CT+10,x]
    if above and below:
        A[CT-8:CT,x]=[0,255,0]; A[CT:CT+8,x]=[255,0,255]
    elif above:   # beside a piece or a hand: clear only the dark line pixels, never the prop
        for y in range(CT-5,CT+6):   # a thin line only: green just above it and no dark just below it
            if A[y,x].mean()<200 and not grn[y,x] and not mag[y,x] and grn[y-3,x] and (mag[y+4,x] or A[y+4,x].mean()>=200):
                A[y,x]=[0,255,0] if y<CT else [255,0,255]
out=os.path.join(KIT,'library/approved-scenes')
Image.fromarray(A.astype(np.uint8)).save(os.path.join(out,'Chess against himself (A eye as drawn).png'))
# 4. pupil moved down into the lower corner of the open eye (supersampled so its edge stays soft)
B=A.copy(); cx,cy=857,443; nx,ny=855,447
navy=(B.mean(2)<110)
pl,_=ndimage.label(navy[cy-9:cy+10,cx-9:cx+10]); k=pl[9,9]
blob=np.zeros((H,W),bool); blob[cy-9:cy+10,cx-9:cx+10]=pl==k
B[ndimage.binary_dilation(blob,iterations=1)]=[255,255,255]
ys,xs=np.where(blob); rx,ry=(xs.max()-xs.min()+1)/2,(ys.max()-ys.min()+1)/2
S=8; pad=20; sub=Image.fromarray(B[ny-pad:ny+pad,nx-pad:nx+pad].astype(np.uint8)).resize((2*pad*S,2*pad*S),Image.NEAREST)
d=ImageDraw.Draw(sub); d.ellipse(((pad-rx)*S,(pad-ry)*S,(pad+rx)*S,(pad+ry)*S),fill=(28,33,70))
B[ny-pad:ny+pad,nx-pad:nx+pad]=np.asarray(sub.resize((2*pad,2*pad),Image.LANCZOS)).astype(int)
Image.fromarray(B.astype(np.uint8)).save(os.path.join(out,'Chess against himself (B eye on the board).png'))
def cutout(arr,x_from=0):
    """Key out the green and magenta with a soft edge and take the colour cast out of the edge pixels (no purple or green fringe)."""
    f=arr.astype(float); r,g,b=f[...,0],f[...,1],f[...,2]
    mspill=np.clip(np.minimum(r,b)-g,0,None); gspill=np.clip(g-np.maximum(r,b),0,None)
    key=((g>180)&(r<120)&(b<120))|((r>200)&(b>200)&(g<100))
    alpha=np.clip(1-np.maximum(mspill,gspill)/110,0,1); alpha[key]=0
    f[...,0]-=mspill*0.5; f[...,2]-=mspill*0.5; f[...,0]=np.where(mspill>0,np.minimum(f[...,0],f[...,2]),f[...,0]); f[...,2]=np.where(mspill>0,np.minimum(f[...,0],f[...,2]),f[...,2])
    f[...,1]-=gspill
    rgba=np.dstack([np.clip(f,0,255).astype(np.uint8),(alpha*255).astype(np.uint8)])
    rgba[:, :x_from, 3]=0
    ys,xs=np.where(rgba[...,3]>20); return Image.fromarray(rgba[ys.min():ys.max()+1,xs.min():xs.max()+1])
for tag,arr in (('A',A),('B',B)):
    cutout(arr).save(os.path.join(KIT,'build/24',f'bazza-chess-{tag}.png'))
    cutout(arr,x_from=400).save(os.path.join(KIT,'build/24',f'bazza-chess-{tag}-nobowl.png'))
print('cut-outs written')
