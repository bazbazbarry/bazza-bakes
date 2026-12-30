import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
im=Image.open('take17.jpg').convert('RGB'); A=np.asarray(im).astype(float); H,W,_=A.shape
navy=np.median(A[A.sum(2)<150].reshape(-1,3),0); white=np.array([252,252,250.])
# 1) far lens: fill the green inside it white (lens rule)
g=(A[:,:,1]>170)&(A[:,:,0]<150)&(A[:,:,2]<150)
lab,n=ndimage.label(g); k=lab[705,1258]; area=(lab==k).sum(); print('lens green region px',area,'label',k)
if k and area<20000:
    reg=ndimage.binary_dilation(lab==k,iterations=1)
    halo=reg&(A[:,:,1]>150)&(A[:,:,1]>A[:,:,0]+40)
    A[(lab==k)|halo]=white
# 2) type on a parallelogram (affine), Fraunces Bold as drawn
def place(lines,TL,TR,BL,inset_u=0.08,inset_v=0.14,fill=1.0,gap=0.10):
    global A
    TL=np.array(TL,float); U=np.array(TR,float)-TL; V=np.array(BL,float)-TL
    O=TL+inset_u*U+inset_v*V; Uu=U*(1-2*inset_u); Vv=V*(1-2*inset_v)
    S=6; fw=int(np.linalg.norm(Uu)*S); fh=int(np.linalg.norm(Vv)*S)
    art=Image.new('L',(fw,fh),0); d=ImageDraw.Draw(art)
    size=fh
    while True:
        f=ImageFont.truetype('Fraunces-Bold.ttf',size)
        bbs=[d.textbbox((0,0),t,font=f) for t in lines]; ws=[b[2]-b[0] for b in bbs]; hs=[b[3]-b[1] for b in bbs]
        tot=sum(hs)+gap*fh*(len(lines)-1)
        if max(ws)<=fw*fill and tot<=fh: break
        size-=2
    y=(fh-tot)/2
    for t,b,h in zip(lines,bbs,hs):
        d.text(((fw-(b[2]-b[0]))/2-b[0], y-b[1]),t,font=f,fill=255); y+=h+gap*fh
    M=np.array([[Uu[0]/fw,Vv[0]/fh],[Uu[1]/fw,Vv[1]/fh]]); Mi=np.linalg.inv(M); a,b_=Mi[0]; c,d2=Mi[1]
    co=(a,b_,-(a*O[0]+b_*O[1]),c,d2,-(c*O[0]+d2*O[1]))
    t=np.asarray(art.transform((W,H),Image.AFFINE,co,resample=Image.BICUBIC)).astype(float)[...,None]/255
    A=A*(1-t)+navy*t
    print(lines,'font size at x6',size)
place(['MOTHER','ISSUES'],(1643,812),(1857,725),(1704,964),inset_u=0.07,inset_v=0.09,gap=0.07)
place(['MOTHER'],(891,1209),(1094,1181),(893,1247),inset_u=0.10,inset_v=0.18)
out=Image.fromarray(np.clip(A,0,255).astype(np.uint8)); out.save('Reading a therapy book.jpeg',quality=95)
out.crop((1150,560,2000,1000)).save('/tmp/c1.png'); out.crop((840,1120,1140,1300)).resize((600,360)).save('/tmp/c2.png'); out.resize((1288,724)).save('/tmp/full22.png')
