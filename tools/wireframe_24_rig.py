"""#24 take 3 wireframe (31 Dec): the agreed #24 composition, his figure posed on tools/rig.py at the approved proportions (rig.P),
with the knight lifted higher so a clear gap of green shows between its base and the tops of the pieces (Baz, 30 Dec 23:10).
Board, pieces, captured pieces and bowl are kept from the take 2 layout; only his figure and the held knight are redrawn."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rig
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src=np.asarray(Image.open(os.path.join(KIT,'layouts','24 Chess against himself.png')).convert('RGB')).astype(int)
Hh,W,_=src.shape; r,g,b=src[...,0],src[...,1],src[...,2]
grn=(g>200)&(r<90)&(b<90); mag=(r>200)&(g<90)&(b>200); CT=int(np.argmax(mag[:,W-5]))
grey=(abs(r-g)<12)&(abs(g-b)<12)&(r>100)&(r<220)
yy,xx=np.mgrid[0:Hh,0:W]
heldknight=(abs(r-31)<14)&(abs(g-41)<14)&(abs(b-74)<16)&(xx>1060)&(xx<1140)&(yy<890)
props=~grn&~mag&~grey&~heldknight&(yy>=780)
A=np.zeros_like(src); A[:]=[0,255,0]; A[CT:]=[255,0,255]
im=Image.fromarray(A.astype(np.uint8)); d=ImageDraw.Draw(im)
FS=-1; NS=-1   # far elbow out to our left; near elbow down by the board, forearm rising to the knight
H=325; HD=H*rig.HEAD_DRAW; k=HD/367; P=rig.P;   # take 4: body at the approved stills' head size (0.30 of the frame), head drawn small for Gemini's growth
DARK=rig.DARK; NAVY=(31,41,74)
def rot(pts,c,a):
    a=math.radians(a); cx,cy=c
    return [(cx+(x-cx)*math.cos(a)+(y-cy)*math.sin(a), cy-(x-cx)*math.sin(a)+(y-cy)*math.cos(a)) for x,y in pts]
def ang(p,q): return math.degrees(math.atan2(q[0]-p[0],q[1]-p[1]))
def elbow(sh,tip,us,fs,side):
    """elbow for an arm whose upper arm and forearm show at us and fs of their length; side +1/-1 picks the bend"""
    L1=P['upper_arm']*H*us; L2=P['forearm']*H*fs+P['hand']*H*0.85
    D=min(math.dist(sh,tip),L1+L2-1); base=ang(sh,tip)
    k=math.degrees(math.acos(max(-1,min(1,(L1*L1+D*D-L2*L2)/(2*L1*D)))))
    a=math.radians(base+side*k); return (sh[0]+L1*math.sin(a), sh[1]+L1*math.cos(a))
def armto(sh,el,tip,watch=False):
    """upper arm to el, forearm and hand on to tip; lengths from rig.P, shortened only where the limb points into the picture"""
    up=math.dist(sh,el)/(P['upper_arm']*H); fo=(math.dist(el,tip)-P['hand']*H*0.85)/(P['forearm']*H)
    assert 0.3<=up<=1.0 and 0.3<=fo<=1.0, (round(up,2),round(fo,2))
    rig.arm(d,sh,H,ang(sh,el),ang(el,tip),upper_scale=up,fore_scale=fo,watch=watch); return round(up,2),round(fo,2)
# he faces our right and hinges forward from the waist over the board: the full chin-to-waist length, tipped, never shortened
hc=(800,370); hang=-24
chin=rot([(hc[0],hc[1]+HD/2)],hc,hang)[0]
LEAN=36   # moderate: a big sideways tip reads as falling over (#22m take 1)
waist=(chin[0]-P['chin_waist']*H*math.sin(math.radians(LEAN)), CT+20)
neck=(chin[0]+(waist[0]-chin[0])*P['neck']/P['chin_waist'], chin[1]+(waist[1]-chin[1])*P['neck']/P['chin_waist'])
lean=math.degrees(math.atan2(chin[0]-waist[0], waist[1]-chin[1]))
nx,ny=math.cos(math.radians(lean)),math.sin(math.radians(lean))
sj=P['shoulder_joint']*H*0.8                                   # three-quarter
near=(neck[0]+nx*sj*0.55, neck[1]+ny*sj*0.55+20); far=(neck[0]-nx*sj*0.45, neck[1]-ny*sj*0.45)
tw=P['chest_w']*H*0.85
d.polygon([(waist[0]-tw/2,waist[1]),(waist[0]+tw/2,waist[1]),(near[0]+45,near[1]+30),(near[0],near[1]-40),(neck[0],neck[1]-30),(far[0]-20,far[1]-40),(far[0]-55,far[1]+20)],fill=rig.BODY)
# far arm (his left, watch): elbow up, hand scratching the back of his head

# head: true size, lowered and tipped down to our right towards the knight
oval=[(hc[0]+P['head_w']/2*HD*math.cos(t),hc[1]+HD/2*math.sin(t)) for t in np.linspace(0,2*math.pi,80)]
d.polygon(rot(oval,hc,hang),fill=rig.HEAD)
face=[(hc[0]+k*40+k*118*math.cos(t),hc[1]+k*30+k*150*math.sin(t)) for t in np.linspace(0,2*math.pi,80)]
d.polygon(rot([(x,y) for x,y in face if y>hc[1]-k*70]+[(hc[0]+k*150,hc[1]-k*70),(hc[0]-k*80,hc[1]-k*70)],hc,hang),fill=rig.FACE)
for gx in (-10,95):
    gl=rot([(hc[0]+gx,hc[1]+k*10),(hc[0]+gx+80,hc[1]+k*10),(hc[0]+gx+80,hc[1]+k*55),(hc[0]+gx,hc[1]+k*55)],hc,hang); d.line(gl+[gl[0]],fill=DARK,width=7)
    e=rot([(hc[0]+gx+58,hc[1]+k*44)],hc,hang)[0]; d.ellipse((e[0]-10,e[1]-10,e[0]+10,e[1]+10),fill=DARK)
d.line(rot([(hc[0]+k*5,hc[1]-k*40),(hc[0]+k*75,hc[1]-k*62)],hc,hang),fill=DARK,width=12)
d.line(rot([(hc[0]+k*105,hc[1]-k*40),(hc[0]+k*175,hc[1]-k*34)],hc,hang),fill=DARK,width=12)
d.polygon(rot([(hc[0]+k*30,hc[1]+k*115),(hc[0]+k*140,hc[1]+k*115),(hc[0]+k*130,hc[1]+k*137),(hc[0]+k*40,hc[1]+k*137)],hc,hang),fill=DARK)
tipc=(chin[0]-0.05*HD, chin[1]+0.02*HD)
# take 6 (Baz): left hand planted flat on the counter, bracing his weight as he leans over the board
wr=(far[0]-40, CT+18)
el_l=(far[0]-175, (far[1]+wr[1])/2+10)
up_l=math.dist(far,el_l)/(P['upper_arm']*H); fo_l=math.dist(el_l,wr)/(P['forearm']*H)
assert 0.3<=up_l<=1 and 0.3<=fo_l<=1, (up_l,fo_l)
rig.arm(d,far,H,ang(far,el_l),ang(el_l,wr),a_hand=-95,upper_scale=up_l,fore_scale=fo_l,watch=True); uf=(round(up_l,2),round(fo_l,2))   # take 8: mirrored below, this braced arm becomes his LEFT (watch) on our right
# near arm (his right, no watch): reaching forward over the board; thumb and two fingers pinch the knight's head, lifted high
kx,kb,kh=1105,735,round(95*H/367)                                            # knight centre x, base y, height: base well above the piece tops
tip=(kx-2,kb-kh+8)
un=armto(near,elbow(near,tip,0.6,0.6,NS),tip,watch=False)   # take 7: Gemini draws him three-quarters towards us, so the knight arm on our right is his LEFT (watch); the braced arm on our left is his right
# take 4: the props were placed at 16 px per cm for a 367 px head; with his head at 325 px every prop shrinks by 325/367, each about
# the middle of its base, so it stays standing on the counter where it was
from scipy import ndimage
SC=H/367
lab,n=ndimage.label(ndimage.binary_dilation(props,iterations=12)); lab=lab*props
base=np.asarray(im).copy()
for i in range(1,n+1):
    m=lab==i
    if m.sum()<200: continue
    ys,xs=np.where(m); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    cut=Image.fromarray(np.where(m[...,None],src,0).astype(np.uint8)[y0:y1,x0:x1]); mk=Image.fromarray((m[y0:y1,x0:x1]*255).astype(np.uint8))
    w2,h2=max(1,round((x1-x0)*SC)),max(1,round((y1-y0)*SC))
    cut=cut.resize((w2,h2),Image.LANCZOS); mk=mk.resize((w2,h2),Image.LANCZOS)
    cx=(x0+x1)/2; nx0=round(cx-w2/2); ny0=y1-h2
    b=Image.fromarray(base); b.paste(cut,(nx0,ny0),mk); base=np.asarray(b).copy()
    print('prop',i,'w',x1-x0,'->',w2,'base y',y1)
im=Image.fromarray(base); d=ImageDraw.Draw(im)
kn=[(kx-17,kb),(kx+17,kb),(kx+20,kb-kh*0.35),(kx+28,kb-kh*0.6),(kx+20,kb-kh*0.88),(kx+2,kb-kh),(kx-14,kb-kh*0.8),(kx-20,kb-kh*0.4)]
d.polygon(kn,fill=NAVY)
d.ellipse((tip[0]-34,tip[1]-38,tip[0]+34,tip[1]+20),fill=rig.HAND)   # fingers over the knight's head
# take 8 (Baz OK, 31 Dec 06:58): mirrored, so he stands on the right turned to our left, as in the approved stills. Takes 3 to 7
# all turned him to our right and every one drooped the moustache and lengthened his face.
from PIL import ImageOps
im=ImageOps.mirror(im)
im.save(os.path.join(KIT,'layouts','24 Chess against himself.png'))
pv=im.copy(); dp=ImageDraw.Draw(pv); e=rot([(hc[0]+k*98,hc[1]+k*44)],hc,hang)[0]; t=(kx,kb-kh*0.5); e=(W-e[0],e[1]); t=(W-t[0],t[1])
for i in range(0,20,2):
    a0=i/20; a1=(i+1)/20; dp.line([(e[0]+(t[0]-e[0])*a0,e[1]+(t[1]-e[1])*a0),(e[0]+(t[0]-e[0])*a1,e[1]+(t[1]-e[1])*a1)],fill=(255,0,0),width=6)
pv.resize((960,540)).save('/tmp/w24.png')
tops=np.where((props&(xx>900)&(xx<1300)).any(1))[0]
print('lean',round(lean),'far arm',uf,'near arm',un,'knight base',kb,'piece tops',tops.min(),'gap',tops.min()-kb)
