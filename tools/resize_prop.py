"""Resize one free-standing prop in a take, about the middle of its base, when it stands alone on flat chroma (green above the
counter line, magenta below). Offered to Baz as a last resort (RULES 1d), never applied without his OK.
Usage: python3 tools/resize_prop.py <in> <out> --box x0,y0,x1,y1 --scale s"""
import argparse
import numpy as np
from PIL import Image
ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out'); ap.add_argument('--box',required=True); ap.add_argument('--scale',type=float,required=True)
a=ap.parse_args(); x0,y0,x1,y1=map(int,a.box.split(','))
im=Image.open(a.src).convert('RGB'); A=np.asarray(im).astype(int); H,W,_=A.shape
r,g,b=A[...,0],A[...,1],A[...,2]; mag=(r>200)&(g<90)&(b>200); grn=(g>200)&(r<90)&(b<90)
ct=int(np.argmax(mag[:,W-5]))
reg=A[y0:y1,x0:x1]; m=~(grn[y0:y1,x0:x1]|mag[y0:y1,x0:x1])
ys,xs=np.where(m); bx0,bx1,by0,by1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
cut=Image.fromarray(reg[by0:by1,bx0:bx1].astype(np.uint8)); mk=Image.fromarray((m[by0:by1,bx0:bx1]*255).astype(np.uint8))
out=A.copy(); yy=np.arange(H)[:,None]
from scipy import ndimage
clear=np.zeros((H,W),bool); clear[y0+by0:y0+by1,x0+bx0:x0+bx1]=m[by0:by1,bx0:bx1]
clear=ndimage.binary_dilation(clear,iterations=4)   # take the soft edge pixels too, so no ghost outline is left
out[clear&(yy<ct)]=[0,255,0]; out[clear&(yy>=ct)]=[255,0,255]
w2,h2=round(cut.width*a.scale),round(cut.height*a.scale)
cx=x0+(bx0+bx1)/2; base=y0+by1
O=Image.fromarray(out.astype(np.uint8)); O.paste(cut.resize((w2,h2),Image.LANCZOS),(round(cx-w2/2),base-h2),mk.resize((w2,h2),Image.LANCZOS))
O.save(a.out); print('prop',bx1-bx0,'->',w2,'px wide')
