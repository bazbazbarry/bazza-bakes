"""Prop scale across the app (2 Jan, Baz on #36: 'why are the scales inconsistent?'). The stage check holds his head at one size,
but nothing held the props. This lays each live pose's jar and glass side by side at the same on-screen scale (the tracker stills:
a 375 screen at 3x, worktop aligned), with a new cut beside them, so a new pose's props are matched to the app's own before it goes in.
  python3 tools/prop_strip.py <new cut.png> <css left%> <css width%> <out.png>
Standard at 375 (measured 2 Jan): the float glass is 39 css tall and 32 wide; the jar body (rim to base) about 45 css tall and 43 wide
(Feed's jar; Day 2 draws it wider and squatter, an existing spread)."""
import sys,numpy as np
from PIL import Image, ImageDraw, ImageFont
T='/home/claude/tracker/a/'; S=3; SW=375*S; SH=round(SW*0.78); WT=round(SH*0.84)
src,left,width,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
im=Image.open(src).convert('RGBA'); pw=311*S*width/100; x=32*S+311*S*left/100; h=pw*im.height/im.width; below=11.111/100*pw
cv=Image.new('RGB',(SW,SH),(0,255,0)); cv.paste((255,0,255),(0,WT,SW,SH)); im=im.resize((round(pw),round(h)),Image.LANCZOS); cv.paste(im,(round(x),round(WT+below-h)),im)
def crop(c,x0,x1): return c.crop((x0,WT-330,x1,WT+40))
live=lambda n:Image.open(T+f's{n}.webp').convert('RGB')
a=np.array(cv).astype(int); fg=~(((a[...,1]>170)&(a[...,0]<120)&(a[...,2]<120))|((a[...,0]>200)&(a[...,2]>200)&(a[...,1]<100)))
cols=np.where(fg[WT-200:WT-5,700:].sum(0)>0)[0]+700; runs=[];s0=cols[0];p=cols[0]
for q in cols[1:]:
    if q>p+8: runs.append((s0,p)); s0=q
    p=q
runs.append((s0,p)); (j0,j1),(g0,g1)=runs[-2],runs[-1]
tiles=[('Feed',crop(live('01'),420,620)),('Rise',crop(live('02'),350,560)),('Day 1',crop(live('32'),340,560)),('Day 2',crop(live('33'),330,560)),
       ('New jar',crop(cv,j0-20,j1+20)),('Float',crop(live('04'),320,480)),('New glass',crop(cv,g0-20,g1+20))]
F=ImageFont.truetype('/home/claude/posekit/tools/Fraunces-Bold.ttf',22)
W=sum(t.width for _,t in tiles)+20*len(tiles); o=Image.new('RGB',(W,420),'white'); d=ImageDraw.Draw(o); x=0
for n,t in tiles: o.paste(t,(x,40)); d.text((x+4,6),n,font=F,fill=0); x+=t.width+20
for y in range(40+330-300,40+331,50): d.line((0,y,W,y),fill=(120,120,120),width=1)
o.save(out); print('saved',out)
