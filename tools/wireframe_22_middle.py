"""#22 rerun test (31 Dec): the agreed #22 pose redrawn at the Middle set (rig.P lengths), to test the new proportions in a scene.
The agreed layout '22 Therapy book' is untouched; this writes '22 Therapy book (Middle test)'.
Joints are placed by hand; every limb length comes from rig.P, foreshortened only where the limb points into or out of the picture."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rig
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L=Image.open(os.path.join(KIT,'layouts','22 Therapy book.png')).convert('RGB'); A=np.asarray(L).copy()
mag=(A[:,:,0]>200)&(A[:,:,2]>200)&(A[:,:,1]<80); CT=int(np.where(mag[:,960])[0].min())
A[:CT,880:]=[0,255,0]
im=Image.fromarray(A); d=ImageDraw.Draw(im)
H=320; P=rig.P; DARK=rig.DARK; BOOK=(36,44,100); BOOK2=(26,32,80); LABEL=(255,233,200)   # take 2: book navy, as it must come out
HD=265; s=HD/367   # take 2: Gemini draws his head about 20% bigger than any plan (body sheet +18%, #22m take 1 +23%), so the head is drawn
                   # 20% small here to land at 320; the body and arms stay at the Middle lengths for 320
def rot(pts,c,a):
    a=math.radians(a); cx,cy=c
    return [(cx+(x-cx)*math.cos(a)+(y-cy)*math.sin(a), cy-(x-cx)*math.sin(a)+(y-cy)*math.cos(a)) for x,y in pts]
def ang(p,q): return math.degrees(math.atan2(q[0]-p[0],q[1]-p[1]))
hc=(1070,470); hang=20
chin=rot([(hc[0],hc[1]+HD/2)],hc,hang)[0]
neck=(chin[0]+0.2*H*0.5, chin[1]+0.2*H*0.87)
sh=(neck[0]-185,neck[1]+70); sr=(neck[0]+190,neck[1]+40)          # his right shoulder (our left), his left (our right)
waist=(1450,CT+20); tw=P['chest_w']*H*0.8   # take 2: hinging forward towards the counter, so the torso is foreshortened, not tipped sideways; tw=P['chest_w']*H*0.8
torso=[(sh[0]-45,sh[1]+20),(sh[0]-10,sh[1]-35),(neck[0],neck[1]-20),(sr[0]+10,sr[1]-35),(sr[0]+55,sr[1]+30),(waist[0]+tw/2,waist[1]),(waist[0]-tw/2,waist[1])]
d.polygon(torso,fill=rig.BODY)
# head, tipped towards the jar, glasses low on the nose, eyes peering over them
oval=[(hc[0]+P['head_w']/2*HD*math.cos(t),hc[1]+HD/2*math.sin(t)) for t in np.linspace(0,2*math.pi,80)]
d.polygon(rot(oval,hc,hang),fill=rig.HEAD)
face=[(hc[0]-40*s+120*s*math.cos(t),hc[1]+40*s+140*s*math.sin(t)) for t in np.linspace(0,2*math.pi,80)]
d.polygon(rot([(x,y) for x,y in face if y>hc[1]-60*s]+[(hc[0]+115*s,hc[1]-60*s),(hc[0]-135*s,hc[1]-60*s)],hc,hang),fill=rig.FACE)
for gx in (-112,-8):
    g=rot([(hc[0]+gx*s,hc[1]+48*s),(hc[0]+(gx+70)*s,hc[1]+48*s),(hc[0]+(gx+70)*s,hc[1]+92*s),(hc[0]+gx*s,hc[1]+92*s)],hc,hang)
    d.line(g+[g[0]],fill=DARK,width=6)
    e=rot([(hc[0]+(gx+20)*s,hc[1]+40*s)],hc,hang)[0]; d.ellipse((e[0]-10,e[1]-8,e[0]+10,e[1]+8),fill=DARK)
d.polygon(rot([(hc[0]-48*s,hc[1]+60*s),(hc[0]-72*s,hc[1]+118*s),(hc[0]-40*s,hc[1]+118*s)],hc,hang),fill=(185,185,185))
d.polygon(rot([(hc[0]-105*s,hc[1]+128*s),(hc[0]-5*s,hc[1]+128*s),(hc[0]-15*s,hc[1]+150*s),(hc[0]-95*s,hc[1]+150*s)],hc,hang),fill=DARK)
# left arm (our right, watch): elbow out and down, the upper arm going back into the picture; forearm up, hand at his glasses
tip=rot([(hc[0]+112*s,hc[1]+66*s)],hc,hang)[0]
el=(1510,810)
up=math.dist(sr,el)/(P['upper_arm']*H); fo=(math.dist(el,tip)-P['hand']*H*0.85)/(P['forearm']*H)
rig.arm(d,sr,H,ang(sr,el),ang(el,tip),upper_scale=up,fore_scale=fo,watch=True)
# book: 24 cm tall (head 23 cm), each cover 16 cm, turned counter clockwise; its top edge level with his moustache
bc=(1220,770); bh=H*24/23*0.9; bw=H*16/23*0.9; ba=22   # take 2: Gemini grew the book less than the head (+14%), so 0.9 lands it at 24 cm against his head; ba=22
back=rot([(bc[0]-bw,bc[1]-bh/2),(bc[0],bc[1]-bh/2),(bc[0],bc[1]+bh/2),(bc[0]-bw,bc[1]+bh/2)],bc,ba)
front=rot([(bc[0],bc[1]-bh/2),(bc[0]+bw,bc[1]-bh/2),(bc[0]+bw,bc[1]+bh/2),(bc[0],bc[1]+bh/2)],bc,ba)
d.polygon(back,fill=BOOK2); d.polygon(front,fill=BOOK)
d.polygon(rot([(bc[0]+bw*0.14,bc[1]-bh/2+bh*0.12),(bc[0]+bw*0.88,bc[1]-bh/2+bh*0.12),(bc[0]+bw*0.88,bc[1]-bh/2+bh*0.48),(bc[0]+bw*0.14,bc[1]-bh/2+bh*0.48)],bc,ba),fill=LABEL)
# right arm (our left, no watch): hangs straight down by his side, elbow at the counter's edge, forearm coming forward to the book's bottom
grip=rot([(bc[0]-bw+45*s,bc[1]+bh/2-30*s)],bc,ba)[0]
el2=(sh[0]+20,sh[1]+P['upper_arm']*H*0.98)
fo2=max(0.3,(math.dist(el2,grip)-P['hand']*H*0.85*0.5)/(P['forearm']*H))
rig.arm(d,sh,H,ang(sh,el2),ang(el2,grip),upper_scale=0.98,fore_scale=fo2)
A2=np.asarray(im).copy(); A2[CT:]=A[CT:]; im=Image.fromarray(A2)
im.save(os.path.join(KIT,'layouts','22 Therapy book (Middle test).png'))
pv=im.copy(); dp=ImageDraw.Draw(pv); eye=rot([(hc[0]-80*s,hc[1]+40*s)],hc,hang)[0]; jar=(735,850)
for i in range(0,24,2): dp.line([(eye[0]+(jar[0]-eye[0])*i/24,eye[1]+(jar[1]-eye[1])*i/24),(eye[0]+(jar[0]-eye[0])*(i+1)/24,eye[1]+(jar[1]-eye[1])*(i+1)/24)],fill=(255,0,0),width=6)
os.makedirs('/tmp/w22',exist_ok=True); pv.resize((960,540)).save('/tmp/w22/pv.png')
print('head top',round(hc[1]-HD/2),'upper L',round(up,2),'fore L',round(fo,2),'fore R',round(fo2,2))
