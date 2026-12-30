import sys
from PIL import Image, ImageDraw, ImageFont
import numpy as np
SRC='/mnt/user-data/uploads/f3c5756a-image.jpg'
TL=np.array([1095,670.]); U=np.array([235,-68.]); V=np.array([82,330.])   # front cover: top-left corner, across, down
def P(u,v): return TL+u*U+v*V
def make(lines, out, u0=0.09,u1=0.91,v0=0.10,v1=0.46):
    im=Image.open(SRC).convert('RGB'); A=np.array(im).astype(float); H,W,_=A.shape
    navy=np.median(A[(A.sum(2)<150)].reshape(-1,3),0)
    white=np.array([250,250,248.])
    # flat label art at 4x: white panel with the title in navy Fraunces Bold
    lw=np.linalg.norm(U)*(u1-u0); lh=np.linalg.norm(V)*(v1-v0); S=4
    fw,fh=int(lw*S),int(lh*S)
    art=Image.new('L',(fw,fh),0); d=ImageDraw.Draw(art)
    pad=0.06*fw; gap=0.06*fh
    size=int(fh*0.42)
    while True:
        f=ImageFont.truetype('Fraunces-Bold.ttf',size)
        bbs=[d.textbbox((0,0),t,font=f) for t in lines]
        widths=[b[2]-b[0] for b in bbs]; hts=[b[3]-b[1] for b in bbs]
        total=sum(hts)+gap*(len(lines)-1)
        if max(widths)<=fw-2*pad and total<=fh-2*pad*fh/fw*1.2: break
        size-=4
    y=(fh-total)/2
    for t,b,h in zip(lines,bbs,hts):
        x=(fw-(b[2]-b[0]))/2-b[0]; d.text((x,y-b[1]),t,font=f,fill=255); y+=h+gap
    # map flat art onto the cover parallelogram (affine), at full size
    O=P(u0,v0); Ux=U*(u1-u0)/fw; Vy=V*(v1-v0)/fh
    M=np.array([[Ux[0],Vy[0]],[Ux[1],Vy[1]]]); Mi=np.linalg.inv(M)
    # output (x,y) -> art (s,t) = Mi @ ((x,y)-O)
    a,b_=Mi[0]; c,d2=Mi[1]
    coeffs=(a,b_,-(a*O[0]+b_*O[1]), c,d2,-(c*O[0]+d2*O[1]))
    txt=np.array(art.transform((W,H),Image.AFFINE,coeffs,resample=Image.BICUBIC)).astype(float)[...,None]/255
    panel=Image.new('L',(fw,fh),255)
    pm=np.array(panel.transform((W,H),Image.AFFINE,coeffs,resample=Image.BICUBIC)).astype(float)[...,None]/255
    A=A*(1-pm)+white*pm
    A=A*(1-txt)+navy*txt
    Image.fromarray(np.clip(A,0,255).astype(np.uint8)).save(out,quality=95)
    print(out,'font size',size)
make(['MOTHER','ISSUES'],'Therapy book MOTHER ISSUES.jpeg')
make(['FREUDIAN','SLICE'],'Therapy book FREUDIAN SLICE.jpeg')
