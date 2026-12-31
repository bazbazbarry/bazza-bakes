"""#03 Starter back in the fridge: true-scale plan (31 Dec, redrawn at THE STAGE size; was a 0.34 grey plan).
Agreed (AGREED #03, card 03): him right of the middle facing our left, leaning in to the mini fridge on the counter at left,
glass door open, the master Kilner jar inside filling it; left (watch) hand settling the jar on the shelf, right hand holding
the door; sight line to the jar. Fridge and jar cut from their approved sheets at true size (fridge 26 cm, jar 14 cm)."""
import os,sys,math
import numpy as np
from PIL import Image,ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import rig
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PR=os.path.join(KIT,'library/props')
W,Hh=1920,1080;CT=round(Hh*0.86);H=round(0.30*Hh*rig.PLAN_SCALE);cm=H/23.0
def keyed(im):
    a=np.array(im.convert('RGB')).astype(int);r,g,b=a[...,0],a[...,1],a[...,2];sp=np.clip(g-np.maximum(r,b),0,None)
    al=np.clip(1-sp/110,0,1);al[(g>170)&(r<130)&(b<130)]=0;a[...,1]-=sp
    return Image.fromarray(np.dstack([np.clip(a,0,255),al*255]).astype(np.uint8),'RGBA')
im=Image.new('RGB',(W,Hh),(0,255,0));im.paste((255,0,255),(0,CT,W,Hh));d=ImageDraw.Draw(im)
# the fridge, front view, 26 cm tall, on the counter at left
fr=keyed(Image.open(os.path.join(PR,'Final props 2 Kitchen kit.jpg')).crop((695,1080,925,1325)))
fr=fr.resize((round(fr.width*26*cm/fr.height),round(26*cm)),Image.LANCZOS)
fx,fy=640,CT+28-fr.height
# its door, cut from the same sprite (the glass panel) and swung open about the right-hand hinge, towards us
A=np.array(fr);door=Image.fromarray(A[round(fr.height*0.18):round(fr.height*0.86),round(fr.width*0.08):round(fr.width*0.86)])
body=A.copy();g0,g1,h0,h1=round(fr.height*0.2),round(fr.height*0.84),round(fr.width*0.1),round(fr.width*0.84)
body[g0:g1,h0:h1,:3]=[236,238,240];body[g0:g1,h0:h1,3]=255      # inside of the fridge, door away
im.paste(Image.fromarray(body),(fx,fy),Image.fromarray(body))
# the jar inside, 14 cm, standing on the shelf, filling the space
jar=Image.open(os.path.join(PR,'Master Kilner jar.png')).convert('RGBA');jar=jar.resize((round(jar.width*14*cm/jar.height),round(14*cm)),Image.LANCZOS)
jx=fx+round(fr.width*0.47-jar.width/2);jy=fy+round(fr.height*0.82)-jar.height
im.paste(jar,(jx,jy),jar)
dw=door.resize((round(door.width*0.38),door.height),Image.LANCZOS)
dl=Image.new('RGBA',(dw.width,dw.height+40),(0,0,0,0));dl.paste(dw,(0,20))
dl=dl.transform(dl.size,Image.AFFINE,(1,0,0,0.25,1,-0.25*0),resample=Image.BICUBIC)   # the near edge drops a little, swung towards us
dxh=fx+round(fr.width*0.88);im.paste(dl,(dxh,fy+round(fr.height*0.14)),dl);d=ImageDraw.Draw(im)
# him: right of the middle, three-quarter view facing our left, leaning in to the fridge
fig=rig.figure(d,(1270,CT+round(0.12*H)),H,view='three_quarter',lean=12,turn_face=1)
ls,rs,hc=fig['ls'],fig['rs'],fig['head']
# right arm (no watch, far side): reaching round to hold the open door by its outer edge
door_edge=(dxh+dw.width-6,fy+round(fr.height*0.45))
rig.limb(d,ls,((ls[0]+door_edge[0])/2+30,ls[1]+0.45*H),rig.P['upper_t']*H,rig.ARM)
rig.limb(d,((ls[0]+door_edge[0])/2+30,ls[1]+0.45*H),door_edge,rig.P['fore_t']*H,rig.ARM)
d.ellipse((door_edge[0]-0.13*H,door_edge[1]-0.16*H,door_edge[0]+0.13*H,door_edge[1]+0.12*H),fill=rig.HAND)
# left arm (watch, near side): reaching into the fridge, hand flat on the side of the jar, settling it
jh=(jx+jar.width-round(0.04*H),jy+round(jar.height*0.55))
el=(rs[0]-0.35*H,rs[1]+0.75*H)
rig.limb(d,rs,el,rig.P['upper_t']*H,rig.ARM);rig.limb(d,el,jh,rig.P['fore_t']*H,rig.ARM)
wx,wy=jh[0]+0.18*H,jh[1]+0.04*H;d.ellipse((wx-0.09*H,wy-0.09*H,wx+0.09*H,wy+0.09*H),fill=rig.DARK)
d.ellipse((jh[0]-0.15*H,jh[1]-0.14*H,jh[0]+0.12*H,jh[1]+0.14*H),fill=rig.HAND)
im.save(os.path.join(KIT,'layouts','03 Starter back in the fridge.png'));im.resize((960,540)).save('/tmp/w03.png')
L=fx;R=rs[0]+0.5*H;print('H',H,'scene',round((R-L)/H,2),'head-heights; fridge',fr.size,'jar',jar.size)
