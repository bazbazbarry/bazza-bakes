"""#24 take 12 wireframe (31 Dec 09:50, Baz yes): 'reading a putt'. He crouches behind the counter, chin almost on it, eyes level
with the pieces, and holds the knight up in front of his eye to line it up against its square; his left hand (watch) grips the
counter edge beside his face. Only his head, shoulders and hands show above the counter. The board is drawn as bare squares:
its pieces are a believable middle game drawn by Gemini from his Printworks set sheet (RULES 14: no stand-in pieces)."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rig
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src=np.asarray(Image.open('/tmp/l24_take8.png').convert('RGB')).astype(int)
Hh,W,_=src.shape; r,g,b=src[...,0],src[...,1],src[...,2]
grn=(g>200)&(r<90)&(b<90); mag=(r>200)&(g<90)&(b>200); CT=int(np.argmax(mag[:,W-5]))
grey=(abs(r-g)<12)&(abs(g-b)<12)&(r>55)&(r<220); yy,xx=np.mgrid[0:Hh,0:W]
bowl=~grn&~mag&~grey&(yy>=780)&(xx<460)
A=np.zeros_like(src); A[:]=[0,255,0]; A[CT:]=[255,0,255]; bowl_dx=150   # take 14 (Baz): the bowl was too far away; move it in towards the board
bw=np.roll(bowl,bowl_dx,axis=1); A[bw]=np.roll(src,bowl_dx,axis=1)[bw]
im=Image.fromarray(A.astype(np.uint8)); d=ImageDraw.Draw(im)
H=325; HD=H;   # take 15: head true to the props in the plan; the whole plan is scaled at the end instead
k=HD/367; P=rig.P; DARK=rig.DARK; NAVY=(31,41,74); WHITE=(255,255,255)
def rot(pts,c,a):
    a=math.radians(a); cx,cy=c
    return [(cx+(x-cx)*math.cos(a)+(y-cy)*math.sin(a), cy-(x-cx)*math.sin(a)+(y-cy)*math.cos(a)) for x,y in pts]
# him: crouched behind the counter to the right of the board, chin just above the counter edge, facing our left along the board
chin=(1270,CT-round(0.45*HD)); hang=8   # take 13 (Baz): up a little, so a bit more of him shows
hc=rot([(chin[0],chin[1]-HD/2)],chin,hang)[0]
d.polygon([(chin[0]-230,CT+5),(chin[0]-170,chin[1]+30),(chin[0]+120,chin[1]+20),(chin[0]+200,CT+5)],fill=rig.BODY)   # shoulders and upper chest                 # just the tops of his shoulders
oval=[(hc[0]+P['head_w']/2*HD*math.cos(t),hc[1]+HD/2*math.sin(t)) for t in np.linspace(0,2*math.pi,80)]
d.polygon(rot(oval,hc,hang),fill=rig.HEAD)
face=[(hc[0]-k*45+k*120*math.cos(t),hc[1]+k*30+k*150*math.sin(t)) for t in np.linspace(0,2*math.pi,80)]
d.polygon(rot([(x,y) for x,y in face if y>hc[1]-k*70]+[(hc[0]+k*75,hc[1]-k*70),(hc[0]-k*165,hc[1]-k*70)],hc,hang),fill=rig.FACE)
for gx,eye in ((-140,'squint'),(-30,'open')):
    gl=rot([(hc[0]+k*gx,hc[1]+k*10),(hc[0]+k*(gx+85),hc[1]+k*10),(hc[0]+k*(gx+85),hc[1]+k*55),(hc[0]+k*gx,hc[1]+k*55)],hc,hang); d.line(gl+[gl[0]],fill=DARK,width=7)
    e=rot([(hc[0]+k*(gx+20),hc[1]+k*32)],hc,hang)[0]
    if eye=='open': d.ellipse((e[0]-9,e[1]-9,e[0]+9,e[1]+9),fill=DARK)
    else: d.line([(e[0]-14,e[1]),(e[0]+22,e[1]-3)],fill=DARK,width=6)
d.polygon(rot([(hc[0]-k*130,hc[1]+k*118),(hc[0]-k*10,hc[1]+k*118),(hc[0]-k*20,hc[1]+k*140),(hc[0]-k*120,hc[1]+k*140)],hc,hang),fill=DARK)
# right arm (no watch, our left): forearm rising from behind the counter, hand holding the knight up just in front of his eye
kx,kb,kh=1075,hc[1]+k*20,round(95*H/367)
wr=(kx+40,kb-kh+45)
d.line([(1150,CT+4),wr],fill=rig.ARM,width=round(P['fore_t']*H))
d.ellipse((wr[0]-40,wr[1]-62,wr[0]+28,wr[1]+18),fill=rig.HAND)
kn=[(kx-15,kb),(kx+15,kb),(kx+18,kb-kh*0.35),(kx+25,kb-kh*0.6),(kx+18,kb-kh*0.88),(kx+2,kb-kh),(kx-12,kb-kh*0.8),(kx-18,kb-kh*0.4)]
d.polygon(kn,fill=NAVY)
# left arm (watch, our right): hand gripping the counter edge beside his face, fingers over the edge, wrist and watch just above it
lw=(1480,CT-55)
d.line([(1515,CT+40),lw],fill=rig.ARM,width=round(P['fore_t']*H))
d.ellipse((lw[0]-38,lw[1]+10,lw[0]+52,CT+30),fill=rig.HAND)
d.ellipse((lw[0]-14,lw[1]-14,lw[0]+14,lw[1]+14),fill=DARK)                     # watch
# board: his real Printworks pieces (take 15), the agreed game less the f6 knight, drawn last so it stands in front of him
import chess_board_24
chess_board_24.draw_printworks(im,(690,1060),U=(52,1),V=(18,-12),pxcm=H/23); d=ImageDraw.Draw(im)
# take 15: scale the whole plan so his head lands near 0.27 of the frame once Gemini has grown it a little; props stay true to him
PS=0.9; sm=im.resize((round(W*PS),round(Hh*PS)),Image.LANCZOS); nct=round(Hh*0.86)
big=Image.new('RGB',(W,Hh),(0,255,0)); big.paste((255,0,255),(0,nct,W,Hh)); big.paste(sm,(round((W-sm.width)*0.62),nct-round(CT*PS))); im=big
A2=np.asarray(im).copy(); A2[CT:][~((A2[CT:,:,0]>200)&(A2[CT:,:,1]<90)&(A2[CT:,:,2]>200))]
im=Image.fromarray(A2); im.save(os.path.join(KIT,'layouts','24 Chess against himself.png')); im.resize((960,540)).save('/tmp/w24p.png')
print('head top',round(hc[1]-HD/2),'eye y',round(hc[1]+k*32),'knight base',round(kb))
