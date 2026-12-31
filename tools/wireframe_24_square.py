"""#24 take 9 wireframe (31 Dec, Baz OK): he stands square behind the angled board, mostly upright with his head tipped down
(Baz: 'he doesn't have to be hinged over'), right hand lifting the knight above the board, left hand (watch) braced flat on the
counter beside it. Props are kept from the take 8 plan (board at its angle, captures, bowl far left); only his figure is redrawn.
Takes 3 to 8 stood him beside the board, tipping sideways and reaching across it: no real player stands like that."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rig
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src=np.asarray(Image.open('/tmp/l24_take8.png' if len(sys.argv)<2 else sys.argv[1]).convert('RGB')).astype(int)
Hh,W,_=src.shape; r,g,b=src[...,0],src[...,1],src[...,2]
grn=(g>200)&(r<90)&(b<90); mag=(r>200)&(g<90)&(b>200); CT=int(np.argmax(mag[:,W-5]))
grey=(abs(r-g)<12)&(abs(g-b)<12)&(r>55)&(r<220)          # his grey shapes, the watch dot and eye marks included
yy,xx=np.mgrid[0:Hh,0:W]
props=~grn&~mag&~grey&(yy>=780)&(xx<460)   # take 11: keep only the bowl; the board is drawn exact by tools/chess_board_24.py
A=np.zeros_like(src); A[:]=[0,255,0]; A[CT:]=[255,0,255]
im=Image.fromarray(A.astype(np.uint8)); d=ImageDraw.Draw(im)
H=325; HD=H*rig.HEAD_DRAW; k=HD/367; P=rig.P; DARK=rig.DARK; NAVY=(31,41,74)
def rot(pts,c,a):
    a=math.radians(a); cx,cy=c
    return [(cx+(x-cx)*math.cos(a)+(y-cy)*math.sin(a), cy-(x-cx)*math.sin(a)+(y-cy)*math.cos(a)) for x,y in pts]
def ang(p,q): return math.degrees(math.atan2(q[0]-p[0],q[1]-p[1]))
def limb(p0,p1,full): return math.dist(p0,p1)/full
# body: square behind the board, a small lean forward, facing us three-quarters to our left
waist=(1060,CT+20); LEAN=8
chin=(waist[0]-P['chin_waist']*H*math.sin(math.radians(LEAN)), waist[1]-P['chin_waist']*H*math.cos(math.radians(LEAN)))
hang=14                                                        # head tipped down towards the board on our left
hc=rot([(chin[0],chin[1]-HD/2)],chin,hang)[0]
neck=(chin[0]+15, chin[1]+P['neck']*H)
sj=P['shoulder_joint']*H*0.9
shR=(neck[0]-sj*0.5, neck[1]+22); shL=(neck[0]+sj*0.5, neck[1]+8)   # his right shoulder on our left, his left on our right
tw=P['chest_w']*H*0.9
d.polygon([(waist[0]-tw/2,waist[1]),(waist[0]+tw/2,waist[1]),(shL[0]+50,shL[1]+40),(shL[0]+10,shL[1]-35),(neck[0],neck[1]-25),(shR[0]-10,shR[1]-35),(shR[0]-50,shR[1]+40)],fill=rig.BODY)
# head, tipped down to our left
oval=[(hc[0]+P['head_w']/2*HD*math.cos(t),hc[1]+HD/2*math.sin(t)) for t in np.linspace(0,2*math.pi,80)]
d.polygon(rot(oval,hc,hang),fill=rig.HEAD)
face=[(hc[0]-k*25+k*125*math.cos(t),hc[1]+k*30+k*150*math.sin(t)) for t in np.linspace(0,2*math.pi,80)]
d.polygon(rot([(x,y) for x,y in face if y>hc[1]-k*70]+[(hc[0]+k*100,hc[1]-k*70),(hc[0]-k*150,hc[1]-k*70)],hc,hang),fill=rig.FACE)
for gx in (-125,-15):
    gl=rot([(hc[0]+k*gx,hc[1]+k*10),(hc[0]+k*(gx+85),hc[1]+k*10),(hc[0]+k*(gx+85),hc[1]+k*55),(hc[0]+k*gx,hc[1]+k*55)],hc,hang); d.line(gl+[gl[0]],fill=DARK,width=7)
    e=rot([(hc[0]+k*(gx+22),hc[1]+k*46)],hc,hang)[0]; d.ellipse((e[0]-9,e[1]-9,e[0]+9,e[1]+9),fill=DARK)   # pupils low and to our left
d.polygon(rot([(hc[0]-k*115,hc[1]+k*118),(hc[0]+k*5,hc[1]+k*118),(hc[0]-k*5,hc[1]+k*140),(hc[0]-k*105,hc[1]+k*140)],hc,hang),fill=DARK)
# right arm (no watch, our left): elbow bent by his side above the board, forearm coming forward, hand lifting the knight
kx,kb,kh=845,748,round(95*H/367)
el=(shR[0]-55, 735); wr=(kx+30, kb-kh-30)
rig.arm(d,shR,H,ang(shR,el),ang(el,wr),a_hand=ang(wr,(kx,kb-kh+8)),upper_scale=limb(shR,el,P['upper_arm']*H),fore_scale=limb(el,wr,P['forearm']*H))
# left arm (watch, our right): down to the counter beside the board, hand planted flat, bracing
wr2=(1330,CT+16); el2=(shL[0]+95, 730)
rig.arm(d,shL,H,ang(shL,el2),ang(el2,wr2),a_hand=95,upper_scale=limb(shL,el2,P['upper_arm']*H),fore_scale=limb(el2,wr2,P['forearm']*H),watch=True)
im=Image.fromarray(np.where(props[...,None],src,np.asarray(im)).astype(np.uint8)); d=ImageDraw.Draw(im)
import chess_board_24
chess_board_24.draw(im,(690,1062),U=(52,1),V=(18,-12),king_h=100); d=ImageDraw.Draw(im)
kn=[(kx-15,kb),(kx+15,kb),(kx+18,kb-kh*0.35),(kx+25,kb-kh*0.6),(kx+18,kb-kh*0.88),(kx+2,kb-kh),(kx-12,kb-kh*0.8),(kx-18,kb-kh*0.4)]
d.polygon(kn,fill=NAVY)
d.ellipse((kx-30,kb-kh-34,kx+30,kb-kh+16),fill=rig.HAND)
im.save(os.path.join(KIT,'layouts','24 Chess against himself.png'))
Z=np.asarray(im).astype(int); tops=np.where((~((Z[...,1]>200)&(Z[...,0]<90)&(Z[...,2]<90)) & (xx>650)&(xx<1260)&(yy>760)&(yy<960)&~((abs(Z[...,0]-Z[...,1])<12)&(abs(Z[...,1]-Z[...,2])<12)&(Z[...,0]>55)&(Z[...,0]<220))).any(1))[0].min()
print('head top',round(hc[1]-HD/2),'chin',round(chin[1]),'knight base',kb,'piece tops',tops,'gap',tops-kb,
      'R arm',round(limb(shR,el,P['upper_arm']*H),2),round(limb(el,wr,P['forearm']*H),2),'L arm',round(limb(shL,el2,P['upper_arm']*H),2),round(limb(el2,wr2,P['forearm']*H),2))
im.resize((960,540)).save('/tmp/w24sq.png')
