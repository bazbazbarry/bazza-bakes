"""Finish #24 Chess against himself (take 15, Baz approved 31 Dec 11:10).
1. Bowl to 1.15 times his head height wide (approved stills: #22 1.06, #21 1.24), about the middle of its base.
2. Far lens: the green showing through it past his cheek filled white.
3. The navy line Gemini draws along the counter top removed on bare counter.
4. Variant B only: upper lid half down and the pupil low on the lower lid, so he looks down at the board, not the knight (Baz).
Writes library/approved-scenes/Chess against himself (A eye as drawn).png and (B eye on the board).png, plus app cut-outs in build/24/."""
import os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=sys.argv[1]
tmp='/tmp/f24_bowl.png'
F=Image.open(SRC).size[0]/1344.0   # every position below is written at 1344 wide; Gemini can also give 2x (Baz 31 Dec)
q=lambda v:int(round(v*F))
subprocess.run([sys.executable,os.path.join(KIT,'tools/resize_prop.py'),SRC,tmp,'--box',','.join(str(q(v)) for v in (110,460,410,700)),'--scale',str(round(1.15/1.37,3))],check=True)
A=np.asarray(Image.open(tmp).convert('RGB')).astype(int); H,W,_=A.shape
r,g,b=A[...,0],A[...,1],A[...,2]; grn=(g>180)&(r<120)&(b<120); mag=(r>200)&(g<100)&(b>200)
CT=int(np.argmax(mag[:,W-5]))
# 2. green (loosely: any green-tinted pixel) not joined to the open background, in his head and hand area: see-through lens
# and specks inside the knight. Each hole takes the colour of what surrounds it (white in a lens, navy in the knight).
gl=(g>r+40)&(g>b+40)
lab,n=ndimage.label(gl); bg=lab[5,5]; yy,xx=np.mgrid[0:H,0:W]
area=(xx>q(740))&(xx<q(1020))&(yy>q(380))&(yy<q(540))
filled=0
for i in np.unique(lab[area&gl&(lab!=bg)]):
    comp=lab==i
    if not (comp&~area).any() and comp.sum()<4000*F*F:
        ring=ndimage.binary_dilation(comp,iterations=2)&~gl
        col=np.median(A[ring],axis=0) if ring.any() else [255,255,255]
        lens=np.where(comp)[1].mean()>q(822)   # right of the knight: the far lens, always white
        A[comp]=[255,255,255] if (lens or col.mean()>140) else [28,33,70]; filled+=int(comp.sum())
print('holes filled',filled)
# 3. counter-top line on bare counter: dark pixels in the band, with green above and magenta below
for x in range(W):
    above=grn[CT-q(10),x]; below=mag[CT+q(10),x]
    if above and below:
        A[CT-q(8):CT,x]=[0,255,0]; A[CT:CT+q(8),x]=[255,0,255]
    elif above:   # beside a piece or a hand: clear only the dark line pixels, never the prop
        for y in range(CT-q(5),CT+q(6)):   # a thin line only: green just above it and no dark just below it
            if A[y,x].mean()<200 and not grn[y,x] and not mag[y,x] and grn[y-q(3),x] and (mag[y+q(4),x] or A[y+q(4),x].mean()>=200):
                A[y,x]=[0,255,0] if y<CT else [255,0,255]
out=os.path.join(KIT,'library/approved-scenes')
Image.fromarray(A.astype(np.uint8)).save(os.path.join(out,'Chess against himself (A eye as drawn).png'))
# 4. Eye B: looking down at the board, not at the knight (Baz 31 Dec 11:36). Moving Gemini's pupil a few pixels still read as
# looking at the knight. In this drawing style a downward look is the upper lid dropped halfway and the pupil low under it, sitting
# on the lower lid line, so the pupil, the lid above it and the line below it are drawn as one joined shape (Baz 11:27: it must
# connect, as A's pupil joins the line under it). Same pupil size as Gemini's (9 by 12 px), same line weight, the house navy.
if F!=1.0: B=A.copy()   # the hand-drawn eye B is retired (Baz 14:45): at other sizes B is just A
else:
  B=A.copy(); cx,cy=857,443
  navy=(A.mean(2)<150)
  win=np.zeros((H,W),bool); win[cy-8:cy+10,cx-8:cx+16]=True
  lab,_=ndimage.label(navy&win); M=lab==lab[cy,cx]                                # Gemini's pupil and its lid stroke
  M=ndimage.binary_dilation(M,iterations=1)&win&(A.mean(2)<235)
  B[M]=[255,255,255]
  lab2,n2=ndimage.label((B.mean(2)<200)&win)                                       # stray specks left in the eye
  for i in range(1,n2+1):
      if (lab2==i).sum()<6: B[lab2==i]=[255,255,255]
  px,py,up,lw,S=852,451,446,2.0,8; x0,y0,w,h=835,425,45,40
  P=lambda x,y:((x-x0)*S,(y-y0)*S)
  L=Image.new('L',(w*S,h*S),0); d=ImageDraw.Draw(L); Pm=Image.new('L',(w*S,h*S),0); dp=ImageDraw.Draw(Pm)
  dp.ellipse([P(px-4.5,py-6),P(px+4.5,py+6)],fill=255)
  ux=[848,853,859,865,869]; uy=[up+2,up-.5,up-1,up,up+2]
  dp.polygon([P(x,y) for x,y in zip(ux,uy)]+[P(869,420),P(848,420)],fill=0)        # the pupil tucks under the lowered lid
  d.line([P(x,y) for x,y in zip(ux,uy)],fill=255,width=int(lw*S),joint='curve')
  d.line([P(px-5.5,py+4),P(px-2,py+6.3),P(px+3,py+6.5),P(px+8,py+4.8),P(px+11,py+2.5)],fill=255,width=int(lw*S),joint='curve')
  m=np.array(Image.fromarray(np.maximum(np.array(L),np.array(Pm))).resize((w,h),Image.LANCZOS)).astype(float)/255
  NAVY=np.array([28,33,70]); reg=B[y0:y0+h,x0:x0+w].astype(float)
  B[y0:y0+h,x0:x0+w]=np.minimum(B[y0:y0+h,x0:x0+w],reg*(1-m[...,None])+NAVY*m[...,None]).astype(int)
print('eye B: lid half down, pupil low on the lower lid')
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
    cutout(arr,x_from=q(400)).save(os.path.join(KIT,'build/24',f'bazza-chess-{tag}-nobowl.png'))
print('cut-outs written')
