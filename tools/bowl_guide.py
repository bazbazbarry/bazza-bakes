"""Red dashed outline of the bowl at a new size, scaled about the middle of its foot (it stays on the counter).
  python3 tools/bowl_guide.py base.png out.png cx rim_cy rim_halfwidth rim_halfheight foot_y foot_halfwidth k"""
import sys,math
import numpy as np
from PIL import Image,ImageDraw
b,o=sys.argv[1:3];cx,rcy,rw,rh,fy,fw,k=map(float,sys.argv[3:10])
im=Image.open(b).convert('RGB');d=ImageDraw.Draw(im)
rim_y=fy-(fy-rcy)*k;rw*=k;rh*=k;fw*=k
def dashed(pts,on=26,off=18,width=9):
    acc=0;draw=True
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        L=math.hypot(x1-x0,y1-y0);t=0
        while t<L:
            seg=min((on if draw else off)-acc,L-t)
            if draw:d.line([(x0+(x1-x0)*t/L,y0+(y1-y0)*t/L),(x0+(x1-x0)*(t+seg)/L,y0+(y1-y0)*(t+seg)/L)],fill=(230,0,0),width=width)
            t+=seg;acc+=seg
            if acc>=(on if draw else off):acc=0;draw=not draw
dashed([(cx+rw*math.cos(a),rim_y+rh*math.sin(a)) for a in np.linspace(0,2*math.pi,120)])
for s in (1,-1): dashed([(cx+s*(fw+(rw-fw)*math.sqrt(max(0,1-t*t))),rim_y+(fy-rim_y)*t) for t in np.linspace(0,1,60)])
dashed([(cx-fw,fy),(cx+fw,fy)]);im.save(o);print(o,'rim width',round(2*rw))
