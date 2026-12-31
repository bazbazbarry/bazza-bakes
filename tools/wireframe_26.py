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
# him: right of centre, three-quarter view facing our left, a slight eager lean, counter at his waist
fig=rig.figure(d,(1430,CT+round(0.12*H)),H,view='three_quarter',lean=8,turn_face=1)
ls,rs,hc=fig['ls'],fig['rs'],fig['head']
# the pad: A3, 42 cm tall, held up on our left of him, its page tilted to us
pad=sprite('Final props 4 Rest moments.jpg',(695,852,1002,1265),height_cm=42)
pd=ImageDraw.Draw(pad);pw,ph=pad.size;P=(120,120,125)
cx,cy=pw*0.5,ph*0.58;R=pw*0.3
pd.ellipse((cx-R,cy-R,cx+R,cy+R),outline=P,width=4)                         # the loaf, in pencil
pd.arc((cx-R*0.55,cy-R*0.8,cx+R*0.45,cy+R*0.8),-70,70,fill=P,width=4)       # one long curved score
pd.line((pw*0.18,ph*0.2,pw*0.72,ph*0.2),fill=P,width=3)                     # the title line, no words
pad=pad.rotate(8,expand=True,resample=Image.BICUBIC)
px,py=round(rs[0]-H*2.45),round(CT-ph-H*0.35)
im.paste(pad,(px,py),pad);d=ImageDraw.Draw(im)
# his right arm (no watch, far side, our left shoulder): out to the pad, hand holding its right-hand edge
edge=(px+pad.width-round(0.06*pad.width),py+round(pad.height*0.62))
rig.limb(d,ls,((ls[0]+edge[0])/2,ls[1]+0.55*H),rig.P['upper_t']*H,rig.ARM)
rig.limb(d,((ls[0]+edge[0])/2,ls[1]+0.55*H),edge,rig.P['fore_t']*H,rig.ARM)
d.ellipse((edge[0]-0.17*H,edge[1]-0.22*H,edge[0]+0.12*H,edge[1]+0.14*H),fill=rig.HAND)
# his left arm (watch, near side, our right shoulder): raised across in front, the pencil tip on the curved score
tip=(px+round(pad.width*0.6),py+round(pad.height*0.6))   # on the curved score line
hand=(tip[0]+round(0.62*H),tip[1]+round(0.30*H))
el=(rs[0]-0.25*H,rs[1]+0.85*H)
rig.limb(d,rs,el,rig.P['upper_t']*H,rig.ARM);rig.limb(d,el,hand,rig.P['fore_t']*H,rig.ARM)
wx,wy=hand[0]+0.12*H,hand[1]+0.05*H;d.ellipse((wx-0.09*H,wy-0.09*H,wx+0.09*H,wy+0.09*H),fill=rig.DARK)  # watch
pen=sprite('Final props 4 Rest moments.jpg',(830,1265,1065,1318),width_cm=18)
ang=math.degrees(math.atan2(hand[1]-tip[1],hand[0]-tip[0]))   # from the lead tip back to his hand
pen=pen.rotate(-8.3-ang,expand=True,resample=Image.BICUBIC)       # the sheet's pencil lies tip-left at -8.3 degrees
im.paste(pen,(round((tip[0]+hand[0])/2-pen.width/2),round((tip[1]+hand[1])/2-pen.height/2)),pen);d=ImageDraw.Draw(im)
d.ellipse((hand[0]-0.16*H,hand[1]-0.16*H,hand[0]+0.16*H,hand[1]+0.16*H),fill=rig.HAND)
# on the counter, in front of the pad: two discarded sheets with near-identical sketches, three paper balls, the lame
sheet=sprite('Final props 5 Rest moments.jpg',(345,1160,732,1290),width_cm=30)
_a=np.array(sheet);_a[:round(45*sheet.height/130),:round(77*sheet.width/387),3]=0;sheet=Image.fromarray(_a)   # the paper ball beside it on the sheet
sheet=sheet.resize((sheet.width,round(sheet.height*0.62)),Image.LANCZOS)   # lying flat on the worktop, seen at our low angle
for i,(sx,sy,rot) in enumerate(((px-round(0.75*H),CT+8,3),(px+round(0.35*H),CT+20,-2))):
    s=sheet.rotate(rot,expand=True,resample=Image.BICUBIC);sd=ImageDraw.Draw(s);w,h=s.size
    sd.ellipse((w*0.38,h*0.3,w*0.62,h*0.7),outline=(120,120,125),width=3);sd.arc((w*0.42,h*0.3,w*0.58,h*0.7),-70,60+i*8,fill=(120,120,125),width=3)
    im.paste(s,(sx,sy),s)
ball=sprite('Final props 5 Rest moments.jpg',(328,1125,422,1205),width_cm=6.5)
for bx,by in ((px-round(0.95*H),CT+round(0.06*H)),(px+round(1.25*H),CT+round(0.02*H)),(px+round(1.5*H),CT+round(0.22*H))):
    im.paste(ball,(bx,by),ball)
lame=sprite('Final props 2 Kitchen kit.jpg',(1295,600,1425,685),width_cm=11)
im.paste(lame,(px+round(1.95*H),CT+round(0.1*H)),lame)
im.save(os.path.join(KIT,'layouts','26 Sketching score patterns.png'));im.resize((960,540)).save('/tmp/w26.png')
L=px-round(0.95*H);Rx=max(rs[0]+0.5*H,hand[0]);print('H',H,'scene',round((Rx-L)/H,2),'head-heights wide; head top',round(hc[1]-H/2))
