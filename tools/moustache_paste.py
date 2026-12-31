"""Paste the approved character-head moustache onto a take, replacing Gemini's: flat navy art, so the paste is the fix.
usage: moustache_paste.py take.png out.png --box x0,y0,x1,y1 --far left|right --far-scale 0.8 --angle DEG [--dx --dy --w]"""
import sys,argparse,numpy as np
from PIL import Image
from scipy import ndimage
p=argparse.ArgumentParser();p.add_argument('take');p.add_argument('out');p.add_argument('--box');p.add_argument('--far',default='left')
p.add_argument('--far-scale',type=float,default=0.8);p.add_argument('--angle',type=float,default=0);p.add_argument('--w',type=int,default=0)
p.add_argument('--dx',type=int,default=0);p.add_argument('--dy',type=int,default=0);p.add_argument('--ref',default='build/03/1 Character head.jpg')
a=p.parse_args()
im=np.array(Image.open(a.take).convert('RGB')).astype(int)
x0,y0,x1,y1=map(int,a.box.split(','))
sub=im[y0:y1,x0:x1];dark=ndimage.binary_opening(sub.sum(2)<250,structure=np.ones((9,9)))   # thick navy only, not nose or mouth lines
lab,n=ndimage.label(dark);sz=ndimage.sum(dark,lab,range(1,n+1));k=int(np.argmax(sz))+1;blob=lab==k
ys,xs=np.where(blob);bx0,bx1,by0,by1=xs.min(),xs.max(),ys.min(),ys.max();print('old moustache',bx1-bx0,'x',by1-by0,'at',x0+bx0,y0+by0)
# erase old: navy blob plus its antialiased rim -> face white
er=ndimage.binary_dilation(blob,iterations=12)&ndimage.binary_dilation(sub.sum(2)<600,iterations=2);navy=sub[blob].mean(0)
er[:max(0,by0-2),:]=False   # never touch the nose above it
sub[er]=[255,255,255]
# reference moustache
r=np.array(Image.open(a.ref).convert('L')).astype(int);rd=ndimage.binary_opening(r<110,structure=np.ones((9,9)));rl,rn=ndimage.label(rd[330:430,190:410]);rs=ndimage.sum(rd[330:430,190:410],rl,range(1,rn+1))
rk=int(np.argmax(rs))+1;rm=ndimage.binary_dilation(rl==rk,iterations=2);soft=np.clip((215-r[330:430,190:410])/140,0,1)*rm;ry,rx=np.where(rm);rm=soft[ry.min():ry.max()+1,rx.min():rx.max()+1]
alpha=Image.fromarray((rm*255).astype(np.uint8))   # antialiased edge kept
W=a.w or (bx1-bx0);s=W/alpha.width;alpha=alpha.resize((W,max(1,round(alpha.height*s))),Image.LANCZOS)
A=np.array(alpha).astype(float)/255;h,w=A.shape;mid=w//2
if a.far=='left':
    L=Image.fromarray((A[:,:mid]*255).astype(np.uint8)).resize((round(mid*a.far_scale),h),Image.LANCZOS);A=np.hstack([np.array(L)/255,A[:,mid:]])
else:
    R=Image.fromarray((A[:,mid:]*255).astype(np.uint8)).resize((round((w-mid)*a.far_scale),h),Image.LANCZOS);A=np.hstack([A[:,:mid],np.array(R)/255])
A=np.array(Image.fromarray((A*255).astype(np.uint8)).rotate(a.angle,expand=True,resample=Image.BICUBIC)).astype(float)/255
h,w=A.shape;cx=x0+(bx0+bx1)//2+a.dx;cy=y0+(by0+by1)//2+a.dy;px,py=cx-w//2,cy-h//2
reg=im[py:py+h,px:px+w].astype(float);im[py:py+h,px:px+w]=(reg*(1-A[...,None])+navy*A[...,None]).astype(int)
Image.fromarray(np.clip(im,0,255).astype(np.uint8)).save(a.out);print('new',w,'x',h,'at',px,py)
