"""#25 A (behind the counter, Baz's Gemini take 22:47): small tweaks only.
1 The clock turned a little towards him: its own front squeezed to 86% and a narrow left side panel added, same lines.
2 Gemini's navy line along the counter top removed on bare counter (the app draws its own worktop line)."""
import numpy as np
from PIL import Image,ImageDraw
SRC='library/approved-scenes/source/25 A behind the counter (Baz Gemini).jpg'
A=np.array(Image.open(SRC).convert('RGB')).astype(int);H,W,_=A.shape
r,g,b=A[...,0],A[...,1],A[...,2];grn=(g>180)&(r<120)&(b<120);mag=(r>190)&(b>190)&(g<110)
CT=int(np.argmax(mag[:,5]))
GC=np.median(A[50:300,50:300].reshape(-1,3),0).astype(int);MC=np.median(A[1300:1420,50:300].reshape(-1,3),0).astype(int);NV=(22,34,71)
# 1 the clock
x0,y0,x1,y1=395,995,572,1192
box=A[y0:y1,x0:x1].copy();bg=(grn|mag)[y0:y1,x0:x1]
ys,xs=np.where(~bg);cx0,cx1,cy0,cy1=xs.min(),xs.max(),ys.min(),ys.max()
clk=Image.fromarray(np.uint8(box[cy0:cy1+1,cx0:cx1+1]));msk=Image.fromarray(np.uint8((~bg[cy0:cy1+1,cx0:cx1+1])*255))
w,h=clk.size
out=A.copy()
import cv2
from scipy import ndimage
hole=np.zeros((H,W),np.uint8);hole[y0:y1,x0:x1]=ndimage.binary_dilation(~bg,iterations=4)*255     # clear the old clock: green above, magenta below
for y in range(y0-6,y1+6):
    for x in range(x0-6,x1+6):
        if hole[y,x]: out[y,x]=GC if y<CT else MC
blur=cv2.GaussianBlur(np.uint8(out),(0,0),2.0).astype(int);edge=(ndimage.binary_dilation(hole>0,iterations=3)&~ndimage.binary_erosion(hole>0,iterations=3))
out[edge]=blur[edge]
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import build_prompt as bp
# the approved angled clock from its prop sheet, mirrored so it turns towards him, its side squeezed so it turns only a little
sp=Image.open('library/props/Final props 2 Kitchen kit.jpg').crop(bp.items('Final props 2 Kitchen kit')[4]).transpose(Image.FLIP_LEFT_RIGHT).convert('RGB')
S=np.array(sp).astype(int);sr,sg,sb=S[...,0],S[...,1],S[...,2];sal=np.clip(1-np.clip(sg-np.maximum(sr,sb),0,None)/110,0,1)
S[...,1]-=np.clip(sg-np.maximum(sr,sb),0,None).astype(int);sal[int(S.shape[0]*0.86):]=0          # drop the sheet's ground shadow lines
sp=Image.fromarray(np.dstack([np.clip(S,0,255),sal*255]).astype(np.uint8),'RGBA');a_=np.array(sp)[...,3]>40
yy,xx=np.where(a_);sp=sp.crop((xx.min(),yy.min(),xx.max()+1,yy.max()+1))
cut=round(sp.width*0.29);L=sp.crop((0,0,cut,sp.height)).resize((round(cut*0.5),sp.height),Image.LANCZOS);R=sp.crop((cut,0,sp.width,sp.height))
c2=Image.new('RGBA',(L.width+R.width,sp.height),(0,0,0,0));c2.alpha_composite(L,(0,0));c2.alpha_composite(R,(L.width,0))
s_=h/c2.height;c2=c2.resize((round(c2.width*s_),h),Image.LANCZOS)
im=Image.fromarray(np.uint8(out));im.paste(c2,(x0+cx1-c2.width,y0+cy1-h+1),c2)
out=np.array(im).astype(int);nw=c2.width;sw=L.width
# 2 the counter-top line on bare counter: green above and magenta below -> no line
for x in range(W):
    if grn[CT-14,x] and mag[CT+8,x]:
        out[CT-9:CT,x]=GC;out[CT:CT+6,x]=MC
Image.fromarray(np.uint8(out)).save('build/25/A/25 A behind the counter.png')
Image.fromarray(np.uint8(out)).crop((300,950,700,1250)).resize((600,450)).save('/tmp/a_clk.png')
print('CT',CT,'clock',w,'->',nw,'side',sw)
