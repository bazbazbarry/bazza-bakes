"""Reframe a take whose whole scene came out zoomed in (31 Dec, #24 take 12: head 0.46 of the frame, every prop zoomed with him).
Shrinks the image so his head lands at the target fraction and puts the counter top back at 86% of the height, filling the new
space with the flat chroma colours (green above the counter line, magenta below). Nothing in the drawing is retouched.
Usage: python3 tools/reframe.py <in> <out> --head <current head fraction> [--target 0.30]"""
import sys, argparse
import numpy as np
from PIL import Image
ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out'); ap.add_argument('--head',type=float,required=True); ap.add_argument('--target',type=float,default=0.30); ap.add_argument('--x',type=float,default=0.5)
a=ap.parse_args()
im=Image.open(a.src).convert('RGB'); W,H=im.size; A=np.asarray(im).astype(int)
mag=(A[...,0]>200)&(A[...,1]<90)&(A[...,2]>200); ct=int(np.argmax(mag[:,W-5]))
s=a.target/a.head; w2,h2=round(W*s),round(H*s); small=im.resize((w2,h2),Image.LANCZOS)
ct2=round(ct*s); new_ct=round(H*0.86)
out=Image.new('RGB',(W,H),(0,255,0)); out.paste((255,0,255),(0,new_ct,W,H))
x0=round((W-w2)*a.x); y0=new_ct-ct2
out.paste(small,(x0,y0)); out.save(a.out); print('scale',round(s,3),'pasted at',x0,y0)
