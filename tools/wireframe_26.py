"""#26 Sketching score patterns: true-scale plan (31 Dec, Baz yes to redrawing at THE STAGE size).
Agreed (AGREED.md #26): him right of centre facing our left; the A3 dot-grid pad held up beside him, tilted to camera, a loaf
circle with a curved score line and a title line on it; the pencil in his other hand pointing at the sketch; on the counter two
discarded sheets with near-identical sketches, three screwed-up paper balls, the UFO lame.
His figure is posed on the rig; every prop is cut from its approved prop sheet at true size (RULES 14: no stand-ins).
Sizes: H (hair to chin, 23 cm) = 0.30 x 1080 x PLAN_SCALE. Scene kept compact for THE STAGE (RULES 15)."""
import os,sys,math
import numpy as np
from PIL import Image,ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import rig
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PR=os.path.join(KIT,'library/props')
W,Hh=1920,1080;CT=round(Hh*0.86);H=round(0.30*Hh*rig.PLAN_SCALE);cm=H/23.0
def sprite(sheet,box,rot=0,height_cm=None,width_cm=None):
    im=Image.open(os.path.join(PR,sheet)).convert('RGB').crop(box);a=np.array(im).astype(int)
    r,g,b=a[...,0],a[...,1],a[...,2];spill=np.clip(g-np.maximum(r,b),0,None)
    al=np.clip(1-spill/110,0,1);al[(g>170)&(r<130)&(b<130)]=0;a[...,1]-=spill.astype(int)
    s=Image.fromarray(np.dstack([np.clip(a,0,255),al*255]).astype(np.uint8),'RGBA')
    f=(height_cm*cm/s.height) if height_cm else (width_cm*cm/s.width)
    s=s.resize((max(1,round(s.width*f)),max(1,round(s.height*f))),Image.LANCZOS)
    return s.rotate(rot,expand=True,resample=Image.BICUBIC) if rot else s
im=Image.new('RGB',(W,Hh),(0,255,0));im.paste((255,0,255),(0,CT,W,Hh));d=ImageDraw.Draw(im)
# 'The art critic' (31 Dec 17:06, Baz yes): leaning back, pad at full arm's length on our left, one eye shut, the pencil held
# upright at arm's length in front of it to 'measure' it like a painter. Right arm (no watch) holds the pad; left (watch) the pencil.
fig=rig.figure(d,(1400,CT+round(0.12*H)),H,view='three_quarter',lean=-12,turn_face=1)
ls,rs,hc=fig['ls'],fig['rs'],fig['head']
pad=sprite('Final props 4 Rest moments.jpg',(695,852,1002,1265),height_cm=42)
pd=ImageDraw.Draw(pad);pw,ph=pad.size;P=(120,120,125)
cx,cy=pw*0.5,ph*0.58;R=pw*0.3
pd.ellipse((cx-R,cy-R,cx+R,cy+R),outline=P,width=4)
pd.arc((cx-R*0.55,cy-R*0.8,cx+R*0.45,cy+R*0.8),-70,70,fill=P,width=4)
pd.line((pw*0.18,ph*0.2,pw*0.72,ph*0.2),fill=P,width=3)
pad=pad.rotate(-6,expand=True,resample=Image.BICUBIC)    # tipped back a little towards him, page to us
# right arm (far side): straight out to our left at shoulder height, fully extended
e,w,h=rig.arm(d,ls,H,-102,-92,upper_scale=0.62,fore_scale=0.72)   # reaching out to our left and towards us: foreshortened
px,py=round(h[0]-pad.width*0.93),round(h[1]-pad.height*0.55)
im.paste(pad,(px,py),pad);d=ImageDraw.Draw(im)
d.ellipse((h[0]-0.2*H,h[1]-0.2*H,h[0]+0.12*H,h[1]+0.16*H),fill=rig.HAND)        # his hand over the pad's edge
# left arm (near side, watch): also out straight to our left, a little lower, pencil upright in his fist at arm's length
e2,w2,h2=rig.arm(d,rs,H,-128,-98,upper_scale=0.62,fore_scale=0.85,watch=True)   # take 3: fist up in his eye line, sighting along the pencil
pen=sprite('Final props 4 Rest moments.jpg',(830,1265,1065,1318),width_cm=18).rotate(-8.3-90,expand=True,resample=Image.BICUBIC)
im.paste(pen,(round(h2[0]-pen.width/2),round(h2[1]-pen.height*0.38)),pen)   # lead tip up;d=ImageDraw.Draw(im)
d.ellipse((h2[0]-0.15*H,h2[1]-0.13*H,h2[0]+0.15*H,h2[1]+0.17*H),fill=rig.HAND)  # fist round the pencil
# the shut eye: a line on the near side of his face; the open eye lined up with the pencil
d.line((hc[0]-0.05*H,hc[1]+0.05*H,hc[0]+0.1*H,hc[1]+0.04*H),fill=rig.DARK,width=6)
d.ellipse((hc[0]-0.27*H,hc[1]+0.0*H,hc[0]-0.21*H,hc[1]+0.06*H),fill=rig.DARK)
hand=h2
# on the counter, in front of the pad: two discarded sheets with near-identical sketches, three paper balls, the lame
sheet=sprite('Final props 5 Rest moments.jpg',(345,1160,732,1290),width_cm=30)
_a=np.array(sheet);_a[:round(45*sheet.height/130),:round(77*sheet.width/387),3]=0;sheet=Image.fromarray(_a)   # the paper ball beside it on the sheet
sheet=sheet.resize((sheet.width,round(sheet.height*0.62)),Image.LANCZOS)   # drawn on after, so the loaf stays round to the eye   # lying flat on the worktop, seen at our low angle
for i,(sx,sy,rot) in enumerate(((px+round(0.2*H),CT+8,3),(px+round(1.2*H),CT+20,-2))):
    s=sheet.rotate(rot,expand=True,resample=Image.BICUBIC);sd=ImageDraw.Draw(s);w,h=s.size
    # take 2 (Baz: 'do they look like bums?'): an oval with an arc on its edge read as two cheeks. Each sheet is a small copy of
    # the pad page instead: title line, round loaf, one score line well inside it, at a different angle on each sheet
    c=(w*0.5,h*0.58);rr=h*0.24
    sd.line((w*0.36,h*0.22,w*0.64,h*0.22),fill=(120,120,125),width=3)
    sd.ellipse((c[0]-rr*1.9,c[1]-rr,c[0]+rr*1.9,c[1]+rr),outline=(120,120,125),width=3)
    a=math.radians(25 if i==0 else -20);dx,dy=math.cos(a)*rr*1.1,math.sin(a)*rr*0.5
    sd.line((c[0]-dx,c[1]-dy,c[0]+dx,c[1]+dy),fill=(120,120,125),width=3)
    im.paste(s,(sx,sy),s)
ball=sprite('Final props 5 Rest moments.jpg',(328,1125,422,1205),width_cm=6.5)
for bx,by in ((px+round(0.05*H),CT+round(0.12*H)),(px+round(1.85*H),CT+round(0.02*H)),(px+round(2.1*H),CT+round(0.22*H))):
    im.paste(ball,(bx,by),ball)
lame=sprite('Final props 2 Kitchen kit.jpg',(1295,600,1425,685),width_cm=11)
im.paste(lame,(px+round(2.55*H),CT+round(0.1*H)),lame)
im.save(os.path.join(KIT,'layouts','26 Sketching score patterns.png'));im.resize((960,540)).save('/tmp/w26.png')
L=px;Rx=rs[0]+0.5*H;print('H',H,'scene',round((Rx-L)/H,2),'head-heights wide; head top',round(hc[1]-H/2))
