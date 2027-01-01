"""Cut an approved green/magenta still for the app at THE STAGE convention: keyed to alpha, cropped to the art, and with exactly
W/9 below the worktop row so the shared '.bzfig{margin-bottom:-11.111%}' puts his worktop on the app's worktop line.
  python3 tools/app_cut.py <approved.png|jpg> <out.png> --hm <hair-to-moustache px in the source> [--lens x0,y0,x1,y1]
Prints the source worktop row, the crop, hm in the output, and the CSS (left/width) that centres the art on a 375 screen."""
import sys,argparse,json
import numpy as np
from PIL import Image
from scipy import ndimage
p=argparse.ArgumentParser();p.add_argument('src');p.add_argument('out');p.add_argument('--hm',type=float,required=True)
p.add_argument('--lens',default='');p.add_argument('--cx',type=float,default=187.5,help='css x on a 375 screen for the art centre')
p.add_argument('--right',type=float,default=None,help='css x of the art right edge (375 = the screen edge, for art that runs off the right)')
a=p.parse_args()
A=np.array(Image.open(a.src).convert('RGB')).astype(float);H,W,_=A.shape;r,g,b=A[...,0],A[...,1],A[...,2]
mag=(r>200)&(b>200)&(g<100);CT=int(np.argmax(mag[:,W-5]))
# see-through glasses: green pockets inside his head area that don't join the open background become white
if a.lens:
    x0,y0,x1,y1=map(int,a.lens.split(','));gl=(g>r+40)&(g>b+40);lab,_=ndimage.label(gl);bgl=lab[3,3]
    for i in np.unique(lab[y0:y1,x0:x1]):
        if i and i!=bgl:
            c=lab==i
            if c.sum()<20000: A[c]=[255,255,255];print('lens pocket filled',int(c.sum()))
r,g,b=A[...,0],A[...,1],A[...,2]
ms=np.clip(np.minimum(r,b)-g,0,None);gs=np.clip(g-np.maximum(r,b),0,None)
key=((g>180)&(r<120)&(b<120))|((r>200)&(b>200)&(g<100))
al=np.clip(1-np.maximum(ms,gs)/110,0,1);al[key]=0
A[...,0]-=ms*0.5;A[...,2]-=ms*0.5;A[...,1]-=gs
o=np.dstack([np.clip(A,0,255),al*255]).astype(np.uint8)
m=ndimage.binary_opening(o[...,3]>40,iterations=3);o[...,3][~ndimage.binary_dilation(m,iterations=6)]=0   # drop JPEG specks in the key
xs=np.where(m.any(0))[0];ys=np.where(m.any(1))[0]
X0,X1,Y0=max(0,xs.min()-4),min(W,xs.max()+5),max(0,ys.min()-4);CW=X1-X0;below=round(CW/9)
PAD=0
if ys.max()>=CT+below:   # art that runs deeper than W/9 below the worktop (a rack's legs): widen with clear margins, same scale
    need=9*(ys.max()-CT+6);PAD=(need-CW+1)//2;print('padded each side',PAD)
    CW=CW+2*PAD;below=round(CW/9)
crop=np.zeros((CT+below-Y0,CW,4),np.uint8);hh=min(H,CT+below)-Y0;crop[:hh,PAD:PAD+(X1-X0)]=o[Y0:Y0+hh,X0:X1]
Image.fromarray(crop).save(a.out)
K=a.hm/69.0;cssw=CW/K;left=(a.right-cssw) if a.right is not None else a.cx-cssw/2
print(json.dumps(dict(worktop=CT,crop=[int(X0),int(Y0),int(X1),int(CT+below)],size=list(crop.shape[1::-1]),hm=a.hm,
  css=dict(left=round((left-32)/311*100,3),width=round(cssw/311*100,3)))))
