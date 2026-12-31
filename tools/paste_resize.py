"""Exact-size paste-up for a one-change Gemini redraw (LESSONS 31 Dec: Gemini copies what it is shown, but treats sizes in
words or outlines loosely). The change is made in pixels at the exact size; Gemini only redraws the joins.
  python3 tools/paste_resize.py <pose> <box x0,y0,x1,y1> <pivot x,y> [--keep x,y,w,h ...]
The box (the bowl, from its back rim down to its foot) is cleared to the background and pasted back scaled about the pivot
(the middle of the foot, so it stays on the counter) to exactly 1.38 x his hm. What hangs into the box from above (dough from
his hands) is kept down to the new rim. --keep restores other original pixels (an arm over the rim).
Needs build/<fold>/base.png from tools/edit_base.py and the bowl's measured rim width: --rim PX."""
import sys,json,os
import numpy as np
from PIL import Image
pose=sys.argv[1];x0,y0,x1,y1=map(int,sys.argv[2].split(','));px,py=map(int,sys.argv[3].split(','))
rim=float(sys.argv[sys.argv.index('--rim')+1])
d=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'build',pose.replace('bz',''))
base=Image.open(d+'/base.png').convert('RGB');A0=np.array(base);m=json.load(open(d+'/base.png.json'));ct=m['ct']
target=1.38*m['hm0']*m['scale'];k=target/rim
isbg=lambda o:((o[...,1]>180)&(o[...,0]<120)&(o[...,2]<120))|((o[...,0]>200)&(o[...,2]>200)&(o[...,1]<100))
f=np.array(base.crop((x0,y0,x1,y1)))
piece=Image.fromarray(np.dstack([f,np.where(isbg(f.astype(int)),0,255).astype(np.uint8)])).resize((int((x1-x0)*k),int((y1-y0)*k)),Image.LANCZOS)
A=A0.copy();A[y0:ct,x0:x1]=[0,255,0];A[max(ct,y0):y1,x0:x1]=[255,0,255]
nx=int(px-(px-x0)*k);ny=int(py-(py-y0)*k)
def restore(ys,xs):
    o=A0[ys,xs];keep=~isbg(o.astype(int));r=A[ys,xs];r[keep]=o[keep];A[ys,xs]=r
row=~isbg(A0[y0-2,x0:x1].astype(int));xs=np.where(row)[0]+x0
if xs.size:   # runs hanging into the box from above: keep each down to the new rim
    runs=np.split(xs,np.where(np.diff(xs)>3)[0]+1)
    for r_ in runs:
        if len(r_)>20: restore(slice(y0,ny+6),slice(r_.min()-2,r_.max()+3))
for kp in [a for i,a in enumerate(sys.argv) if i>0 and sys.argv[i-1]=='--keep']:
    kx,ky,kw,kh=map(int,kp.split(','));restore(slice(ky,ky+kh),slice(kx,kx+kw))
for fp in [a for i,a in enumerate(sys.argv) if i>0 and sys.argv[i-1]=='--fill']:   # behind the old bowl: his white shirt or apron
    fx,fy,fw,fh=map(int,fp.split(','));fy2=min(fy+fh,ct);A[fy:fy2,fx:fx+fw]=[255,255,255]
out=Image.fromarray(A);out.paste(piece,(nx,ny),piece)
o=d+f'/exact/1 {pose.replace("bz","").capitalize()} exact size (paste-up).png';os.makedirs(d+'/exact',exist_ok=True);out.save(o)
base.save(d+f'/exact/2 {pose.replace("bz","").capitalize()} approved (for detail).png')
print(o,'k',round(k,3),'rim',round(rim),'->',round(target))
