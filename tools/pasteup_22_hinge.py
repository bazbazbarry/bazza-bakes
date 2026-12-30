import numpy as np, sys
from PIL import Image, ImageFilter, ImageDraw
base=Image.open('/mnt/user-data/uploads/c45da679-image.jpg').convert('RGB'); B=np.asarray(base).astype(float)
H,W,_=B.shape; CT=1241
k,sh,grow,head_ang,bdx,bdy,bang=[float(v) for v in sys.argv[1:8]]
a=B.astype(int)
navy=np.median(B[a.sum(2)<150].reshape(-1,3),0)
nong=~((a[:,:,1]>180)&(a[:,:,0]<140)&(a[:,:,2]<140))
fig=np.zeros((H,W),bool); fig[:CT-8,1150:2200]=nong[:CT-8,1150:2200]
F=np.asarray(Image.fromarray((fig*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5)))>128
src=base.copy(); d=ImageDraw.Draw(src)
for (cx,cy,bx,by) in [(1492,385,1478,394),(1603,375,1590,386)]:
    d.ellipse((cx-15,cy-15,cx+15,cy+9),fill=(255,255,255)); d.ellipse((bx-12,by-13,bx+12,by+5),fill=tuple(int(v) for v in navy))
S=np.asarray(src).astype(float)
# 1) head tip (head + glasses hand) about the neck, before the warp
def rot_layer(img,mask,ang,c):
    L=Image.fromarray(img.astype(np.uint8)).convert('RGBA'); L.putalpha(Image.fromarray((mask*255).astype(np.uint8)))
    return np.asarray(L.rotate(ang,center=c,resample=Image.BICUBIC)).astype(float)
from PIL import ImageDraw as _D
BOOKPOLY=[(1182,520),(1278,500),(1300,512),(1440,585),(1500,555),(1650,503),(1700,508),(1742,518),(1748,990),(1182,990)]
_m=Image.new('L',(W,H),0); _D.Draw(_m).polygon(BOOKPOLY,fill=255); BOOK=np.asarray(_m)>0
hm=np.zeros((H,W),bool); hm[:600,1300:1760]=True; hm[:600,1760:1910]=True; hm&=F&~BOOK
R=rot_layer(S,hm,head_ang,(1600,560)); al=R[...,3:]/255
S2=S.copy(); F2=F.copy()
S2[hm]=[0,255,0]; F2=F2&~hm   # no unrotated head left behind (Baz: duplicated head and hairline)
S2=S2*(1-al)+R[...,:3]*al; F2=F2|(al[...,0]>0.5); HM2=(al[...,0]>0.5)
# 2) waist hinge seen from the front: torso foreshortens, upper body comes down, a touch bigger and towards the jar
WY,WX=900,1700
yy,xx=np.mgrid[0:H,0:W].astype(float)
t=np.clip((WY-yy)/WY,0,1)            # 0 at waist, 1 at top
sy=np.where(yy<WY, WY-(WY-yy)/k, yy)
s=1+grow*t
sx=WX+(xx-WX-sh*t)/s
sy=np.where(yy<WY, WY-(WY-sy)/s*1.0, sy)
sx=np.clip(sx,0,W-1); sy=np.clip(sy,0,H-1)
xi=np.round(sx).astype(int); yi=np.round(sy).astype(int)
Wimg=S2[yi,xi]; WF=F2[yi,xi]; HMW=HM2[yi,xi]
# 3) book + right hand: closer to him, lower, a little counter clockwise
bm=BOOK.copy(); bm[830:1135,1330:1580]=True
bm_w=bm[yi,xi]&WF
BR=rot_layer(Wimg,bm_w,bang,(1470,760))
BL=Image.fromarray(BR.astype(np.uint8),'RGBA'); bk=Image.new('RGBA',(W,H),(0,0,0,0)); bk.paste(BL,(int(bdx),int(bdy)),BL)
BK=np.asarray(bk).astype(float); ba=BK[...,3:]/255
out=B.copy(); out[:CT,1140:]=[0,255,0]
body=WF&~bm_w
out[body]=Wimg[body]
hole=bm_w&~(ba[...,0]>0.5)
bod=(WF&~bm_w).astype(int); cl=np.cumsum(bod,1); left=cl>0; cr=np.cumsum(bod[:, ::-1],1)[:, ::-1]; right=cr>0
torso=left&right
out[hole&torso]=[255,255,255]
out=out*(1-ba)+BK[...,:3]*ba
BKA=ba[...,0]>0.5
zone=np.zeros((H,W),bool); zone[520:780,1150:1765]=True
out[zone&~HMW&~BKA]=[0,255,0]
out[CT:]=B[CT:]
out[:, :1140]=np.where((WF|(ba[...,0]>0.5))[:, :1140,None], out[:, :1140], B[:, :1140])
O=np.clip(out,0,255).astype(np.uint8)
Image.fromarray(O).save('pasteD.jpg',quality=93); Image.fromarray(O).resize((1288,724)).save('/tmp/pasteD.png')
