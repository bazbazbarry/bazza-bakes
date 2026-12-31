"""#25 paste-up on take 2 (Baz 22:35): his near (watch) arm moved to come from his real shoulder, just behind the panda, so it
wraps the front of the panda with the elbow on the counter; his back cut down to a low, sitting slope; the clock moved left.
Rough on purpose: Gemini only tidies the joins. Head, face, pillow and panda stay take 2's pixels."""
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage
SRC='library/approved-scenes/source/25 take 2 (base for the edit).jpg'
A=np.array(Image.open(SRC).convert('RGB')).astype(int);H,W,_=A.shape;CT=1166
G=np.median(A[50:300,50:300].reshape(-1,3),0).astype(int);MG=np.median(A[1300:1420,50:300].reshape(-1,3),0).astype(int);NV=np.array([22,34,71]);WH=np.array([250,250,248])
green=(A[...,1]>200)&(A[...,0]<100)&(A[...,2]<100)
def poly(P):
    m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon(P,fill=255);return np.array(m)>0
# 1 his near arm, from the rolled sleeve at the old shoulder to his hand and watch
ARM=poly([(1890,612),(2000,578),(2150,610),(2205,690),(2262,870),(2276,1000),(2262,1082),(2228,1120),(1898,1126),(1892,1186),(1648,1182),(1622,1120),(1640,1038),(1760,1012),(1890,962),(1990,905),(2010,800),(1960,700)])
ARM&=~green
DX,DY=-235,20
out=A.copy()
# 2 his body: everything right of his head becomes a low back that slopes down to the counter (he sits); outside it, green
BODY=poly([(1330,700),(1420,640),(1540,598),(1680,580),(1820,585),(1930,615),(2010,680),(2060,790),(2085,930),(2095,1060),(2100,CT)]+[(1330,CT)])
old=(~green)&(np.arange(W)[None,:]>1330)&(np.arange(H)[:,None]<CT+10)
panda_keep=poly([(1380,690),(1470,640),(1640,660),(1800,700),(1900,760),(1960,860),(1980,1000),(2120,1060),(2130,1190),(1880,1200),(1640,1120),(1400,1060)])
reg_all=(np.arange(W)[None,:]>1330)&(np.arange(H)[:,None]<CT+10)
out[reg_all&~BODY&~panda_keep&(np.arange(H)[:,None]<CT)]=G   # the old dome and its antialiased halo
out[reg_all&~BODY&~panda_keep&(np.arange(H)[:,None]>=CT)]=MG
# inside the new back, right of the panda: plain shirt (old arm and folds cleared)
clear=BODY&~panda_keep&(np.arange(W)[None,:]>1700)
out[clear]=WH
# the new outline of his back
im=Image.fromarray(np.uint8(out));d=ImageDraw.Draw(im)
d.line([(1420,640),(1540,598),(1680,580),(1820,585),(1930,615),(2010,680),(2060,790),(2085,930),(2095,1060),(2100,CT)],fill=tuple(NV),width=9,joint='curve')
out=np.array(im).astype(int)
# 3 the arm, laid in from his real shoulder
ys,xs=np.where(ARM);ty=np.clip(ys+DY,0,H-1);tx=np.clip(xs+DX,0,W-1);out[ty,tx]=A[ys,xs]
# 4 the clock three quarters of its width to the left
CB=(470,1000,690,1200);clk=A[CB[1]:CB[3],CB[0]:CB[2]].copy();cm=~((clk[...,1]>200)&(clk[...,0]<100)&(clk[...,2]<100))
cm&=~((clk[...,0]>200)&(clk[...,2]>200)&(clk[...,1]<100))
reg=out[CB[1]:CB[3],CB[0]:CB[2]];reg[cm]=np.where(np.arange(CB[1],CB[3])[:,None,None]<CT,G,[255,0,255])[np.where(cm)[0],0] if False else reg[cm]
cy,cx=np.where(cm)
for y,x in zip(cy,cx): out[CB[1]+y,CB[0]+x]=G if CB[1]+y<CT else MG
for y,x in zip(cy,cx): out[CB[1]+y,CB[0]+x-105]=clk[y,x]
o=out;gm=(o[...,1]>200)&(o[...,0]<100)&(o[...,2]<100);bad=gm&(np.arange(H)[:,None]>=CT-2)&(np.arange(H)[:,None]<CT+14)&(np.arange(W)[None,:]>1300)
o[bad]=MG                                            # green specks left on the counter line
Image.fromarray(np.uint8(np.clip(out,0,255))).save('build/25/paste/1 Paste-up.png')
Image.fromarray(np.uint8(np.clip(out,0,255))).resize((1288,724)).save('/tmp/pu.png')
