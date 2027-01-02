"""Measure a prop's inside width at app scale (2 Jan prop audit). From a seed inside the prop's white fill, each row is run out left
and right until the prop's own dark outline; the widest such row within +-R css of the seed is the prop's width (outline to outline,
plus the line). Neighbouring hands or bodies can't merge in, because the outline stops the run. Tracker stills: 3 px per css.
  used from python: width(still_png, x, y, r_css)"""
import numpy as np
from PIL import Image
_c={}
def img(p):
    if p not in _c: _c[p]=np.array(Image.open(p).convert('RGB')).astype(int)
    return _c[p]
def width(p,x,y,r=12,line=3):
    a=img(p); best=None
    for yy in range(y-r*3,y+r*3+1,2):
        row=a[yy]; light=row.min(1)>150
        if not light[x]: continue
        l=x
        while l>0 and light[l-1]: l-=1
        rr=x
        while rr<len(row)-1 and light[rr+1]: rr+=1
        w=rr-l+2*line
        if best is None or w>best[0]: best=(w,yy,l,rr)
    return None if best is None else (round(best[0]/3,1),best[1],best[2],best[3])
