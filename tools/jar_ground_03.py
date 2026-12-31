"""#03: the master Kilner jar (prop sheet) standing on the fridge floor near the front, at true size (0.66 x hm, as the feed pose),
with his hand lowered onto its lid. Base: Gemini's joins tidy of take 2 (clean hand, take 2's face, untouched)."""
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage
G=np.array(Image.open('/mnt/user-data/uploads/119f5bbe-image.jpg').convert('RGB')).astype(int);H,W,_=G.shape;L=G.sum(2)
NV=[22,34,71];fl=G[820:1230,800:1170].reshape(-1,3);WH=np.median(fl[fl.sum(1)>720],0).astype(int)      # navy, the fridge's own off-white
# his hand and forearm: traced round, then only its own fill and lines
P=[(965,860),(995,832),(1040,812),(1100,797),(1215,798),(1245,806),(1295,836),(1318,846),(1318,1014),(1290,1014),(1240,1002),(1180,954),(1140,926),(1080,917),(1025,914),(968,897)]
m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon(P,fill=255);poly=np.array(m)>0
wl,_=ndimage.label((L>450)&poly);core=(wl==wl[880,1150])&(wl>0)
hsil=(ndimage.binary_dilation(core,iterations=9)&poly)&(core|(L<720))
# 1 take the hand out: behind it, the fridge inside, its back-wall line, its front frame, and the wrist itself past the frame
bg=G.copy();ys,xs=np.where(hsil)
for x in np.unique(xs):
    c=ys[xs==x]
    bg[c,x]=(NV if 1175<=x<=1177 else WH) if x<1224 else (G[1060,x] if x<1294 else G[c,x])
# 2 take Gemini's tall jar out
dk=L<450;sil=np.zeros((H,W),bool)
for y in range(850,1240):
    q=np.where(dk[y,800:1168])[0]
    if len(q)>1: sil[y,800+q.min():800+q.max()+1]=True
sil=ndimage.binary_dilation(sil,iterations=3);sil[:,:798]=False;sil[:,1171:]=False;sil&=~hsil
bg[sil]=WH;bg[1174:1176,795:1175]=NV
# 3 the approved jar, standing on the floor near the front
hm=483;h=round(0.66*hm);base=1224
J=Image.open('library/props/Master Kilner jar.png').convert('RGBA');w=round(J.width*h/J.height)
J=np.array(J.resize((w,h),Image.LANCZOS)).astype(float);J[...,:3][J[...,:3].mean(2)>190]=WH
cx=985;px,py=cx-w//2,base-h;a=np.clip((J[...,3:]/255-0.15)/0.7,0,1)
reg=bg[py:py+h,px:px+w].astype(float);bg[py:py+h,px:px+w]=(reg*(1-a)+J[...,:3]*a).astype(int)
# 4 the hand, lowered onto the lid (his fingers were on the lid top at y 870), tapering to nothing at the wrist
drop=py-870;out=bg.copy()
for x in np.unique(xs):
    d=int(round(drop*np.clip((1318-x)/(1318-1200),0,1)));c=ys[xs==x];out[np.clip(c+d,0,H-1),x]=G[c,x]
Image.fromarray(np.uint8(np.clip(out,0,255))).save('build/03/final/Back in the fridge.png')
print('jar',w,'x',h,'top',py,'base',base,'hand drop',drop)
