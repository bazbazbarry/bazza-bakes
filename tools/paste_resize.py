"""Exact-size paste-up for a one-change Gemini redraw (31 Dec: Gemini copies what it is shown, but treats an outline or a
percentage loosely: asked 0.83 it gave 0.76, asked 0.92 it changed nothing). So the change is made in pixels at the exact
size first, and Gemini is only asked to redraw the joins cleanly.
  python3 tools/paste_resize.py base.png out.png x0 y0 x1 y1 pivot_x pivot_y k
Takes the box (x0,y0)-(x1,y1), clears it to the green/magenta background, and pastes it back scaled by k about the pivot
(the middle of the bowl's foot, so it stays on the counter). Anything outside the box is untouched."""
import sys,json
import numpy as np
from PIL import Image
b,o=sys.argv[1:3];x0,y0,x1,y1,px,py=map(int,sys.argv[3:9]);k=float(sys.argv[9])
im=Image.open(b).convert('RGB');A=np.array(im);H,W=A.shape[:2]
ct=json.load(open(b+'.json'))['ct'] if __import__('os').path.exists(b+'.json') else int(np.argmax((A[:,5,0]>200)&(A[:,5,1]<100)))
piece=im.crop((x0,y0,x1,y1))
f=np.array(piece).astype(int);r,g,bb=f[...,0],f[...,1],f[...,2]
bg=((g>180)&(r<120)&(bb<120))|((r>200)&(bb>200)&(g<100))
rgba=np.dstack([f.astype(np.uint8),np.where(bg,0,255).astype(np.uint8)])
piece=Image.fromarray(rgba).resize((int((x1-x0)*k),int((y1-y0)*k)),Image.LANCZOS)
A[y0:min(y1,ct),x0:x1]=[0,255,0];A[max(y0,ct):y1,x0:x1]=[255,0,255]
out=Image.fromarray(A);nx=int(px-(px-x0)*k);ny=int(py-(py-y0)*k)
out.paste(piece,(nx,ny),piece);out.save(o);print(o,'piece now at',nx,ny,'size',piece.size)
