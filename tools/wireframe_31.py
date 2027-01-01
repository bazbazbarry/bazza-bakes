"""#31 The weekend paper (bench rest), redrawn 31 Dec at THE STAGE size with the true-scale checks (Baz 23:36: run the agreed ideas
through the latest tests). Composition as agreed: him a little right of the middle, the open Flour Times held wide in both hands,
his head at its left end peering over the top-left corner at the dough round resting on the counter on the left, the scraper beside
it. True sizes: head 23 cm; paper 75 cm wide (a weekend broadsheet folded in half, as the approved art); dough 20 x 8 cm;
scraper 15 x 11 cm. Checks: each arm from its own shoulder; his sight line clears the paper's top-left corner; things standing on
the counter have their base inside the counter strip."""
import os,sys,math
import numpy as np
from PIL import Image,ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import rig, build_prompt as bp
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PR=os.path.join(KIT,'library/props')
PAPER_BOX=(10,80,971,516)
W,Hh=1920,1080;CT=round(Hh*0.86);H=round(0.30*Hh*rig.PLAN_SCALE);cm=H/23.0
def keyed(im):
    a=np.array(im.convert('RGB')).astype(int);r,g,b=a[...,0],a[...,1],a[...,2];sp=np.clip(g-np.maximum(r,b),0,None)
    al=np.clip(1-sp/110,0,1);al[(g>170)&(r<130)&(b<130)]=0;a[...,1]-=sp
    return Image.fromarray(np.dstack([np.clip(a,0,255),al*255]).astype(np.uint8),'RGBA')
def sprite(sheet,i):
    bx=bp.items(sheet)[i];k=keyed(Image.open(os.path.join(PR,sheet+'.jpg')).crop(bx));a=np.array(k)[...,3]>40;ys,xs=np.where(a)
    return k.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def size(im,w=None,h=None):
    s=(w/im.width) if w else (h/im.height);return im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
im=Image.new('RGBA',(W,Hh),(0,255,0,255));d=ImageDraw.Draw(im);d.rectangle((0,CT,W,Hh),fill=(255,0,255,255))
fig=rig.figure(d,(880,CT+round(0.12*H)),H,view='front',lean=0,turn_face=1)
ls,rs,hc=fig['ls'],fig['rs'],fig['head']
eye=(hc[0]-0.12*H,hc[1]-0.02*H)
# the paper: 75 cm wide, in front of his chest, its top edge just under his nose; his head at its left end
pap=Image.open(os.path.join(PR,'Flour Times (paper).png')).convert('RGBA');pap=size(pap,w=75*cm)   # the redesigned Flour Times (1 Jan), 75 x 41 cm
top=round(hc[1]+0.16*H);left=round(hc[0]-0.22*H)
# its bottom edge rests on the counter, as in the agreed layout (Baz, 1 Jan): the art continues its text columns down to the counter
need=CT+4-top
if pap.height<need:
    band=pap.crop((0,pap.height-96,pap.width,pap.height-8));ext=Image.new('RGBA',(pap.width,need));ext.paste(pap,(0,0));y=pap.height-8
    while y<need: ext.paste(band,(0,y));y+=band.height
    h0=pap.height-8;pap=ext.crop((0,0,pap.width,need))
    # the jar panel ends where the art ends; below it, just its plain background
    pa=np.array(pap);x0p,x1p=round(0.322*pap.width),round(0.487*pap.width);bgc=pa[h0-30,x0p+6].copy()
    pa[h0:,x0p:x1p]=bgc;pap=Image.fromarray(pa,'RGBA')
# the fold is the part nearest us (we see the outside of the spread), so it reaches lowest on the counter and the outer
# corners, further back, stand higher (Baz 11:04); the top still sags a little between the corners he holds.
# real newspaper, not a board (Baz, 1 Jan 10:27: take 3 copied a dead-flat rectangle from this plan): the two pages angle in to
# the fold, which dips; the top edge sags from the corners he holds down to the fold; the left edge bows; two sheet edges behind.
def paperwarp(p):
    w,h=p.size;M=round(0.08*h);src=Image.new('RGBA',(w+2*M,h+2*M),(0,0,0,0));src.paste(p,(M,M))
    def top(sx):                                   # top edge offset in px for 0..1 across (negative = higher)
        if sx<=0.5: return h*(-0.04+0.09*(sx/0.5)**1.6)
        return h*(0.05+0.03*((sx-0.5)/0.5)-0.08*math.exp(-((sx-0.75)/0.1)**2))   # lifted where his left hand holds the top edge, the free corner flopping forward    # the right page lifts to the corner his left hand holds up
    def inv(x,y):                                  # dest (in padded frame) -> src (padded)
        sx=min(1,max(0,(x-M)/w)); bow=-0.012*w*math.sin(math.pi*min(1,max(0,(y-M)/h)))*(1-min(1,sx*6))
        sx=min(1,max(0,(x-M-bow)/w)); t0=M+top(sx); b0=M+h+0.045*h*(1-abs(2*sx-1)); t=(y-t0)/(b0-t0)
        return (M+sx*w, M+t*h)
    mesh=[];S=12;DW,DH=w+2*M,h+2*M
    for yy in range(0,DH,S):
        for xx in range(0,DW,S):
            box=(xx,yy,min(DW,xx+S),min(DH,yy+S))
            q=[inv(box[0],box[1]),inv(box[0],box[3]),inv(box[2],box[3]),inv(box[2],box[1])]
            mesh.append((box,[c for pt in q for c in pt]))
    out=src.transform((DW,DH),Image.MESH,mesh,resample=Image.BICUBIC)
    # its outline: the top edge curve, the fold line, the sheets behind
    al=np.array(out)[...,3]>40;return out,M,top,w,h
warped,M,topf,pw,ph=paperwarp(pap)
back=Image.new('RGBA',warped.size,(0,0,0,0));bd=ImageDraw.Draw(back)
sil=Image.fromarray((np.array(warped)[...,3]>40).astype(np.uint8)*255)
for k,(ox,oy) in enumerate(((-10,-12),(8,-20))):     # two loose sheets peeking out behind, at the top and the outer edges
    st=sil.resize((sil.width,sil.height-oy),Image.NEAREST)        # taller by the lift, so its bottom still reaches the counter
    sh=Image.new('RGBA',(warped.width,warped.height),(0,0,0,0));sh.paste((222,184,166,255),(ox,oy),st);back.alpha_composite(sh)
back.alpha_composite(warped);pap=back
pd=ImageDraw.Draw(pap)
fx=M+pw/2;pd.line((fx,M+topf(0.5),fx,M+ph+0.045*ph),fill=(22,34,71,255),width=4)                 # the centre fold
im.alpha_composite(pap,(left-M,top-M));d=ImageDraw.Draw(im)
# hands (Baz 11:10, take 4 grew a third hand reaching the far corner): right hand on the left edge a third down; left hand on the top edge 0.8 across, a comfortable reach from his shoulder
rh=(left+0.04*H,top+0.38*H);lh=(left+0.75*pw,top-0.05*ph)
el=(ls[0]-0.18*H,ls[1]+0.85*H)   # his right arm: down from his shoulder, the elbow by his side, the forearm forward to the paper edge
rig.limb(d,ls,el,rig.P['upper_t']*H,rig.ARM);rig.limb(d,el,rh,rig.P['fore_t']*H,rig.ARM)
for c in (rh,lh): d.ellipse((c[0]-0.15*H,c[1]-0.12*H,c[0]+0.15*H,c[1]+0.12*H),fill=rig.HAND)
wx,wy=lh[0]+0.2*H,lh[1]+0.08*H;d.ellipse((wx-0.09*H,wy-0.09*H,wx+0.09*H,wy+0.09*H),fill=rig.DARK)
# the dough round on the counter on the left, its base inside the counter strip; the scraper lying flat beside it
dough=size(sprite('Final props 8 Dough and scraper',0),w=20*cm);dx=180;im.alpha_composite(dough,(dx,CT+24-dough.height))
scr=size(sprite('Final props 8 Dough and scraper',2),h=15*cm).rotate(90,expand=True,resample=Image.BICUBIC)
scr=scr.resize((scr.width,max(8,round(scr.height*0.18))))          # lying flat, seen nearly edge-on from our eye level
im.alpha_composite(scr,(dx+dough.width+30,CT+30-scr.height));d=ImageDraw.Draw(im)
# his sight line, to the dough: must clear the paper's top-left corner
tgt=(dx+dough.width/2,CT+24-dough.height*0.6)
def dashed(a,b,seg=18):
    L=math.dist(a,b);n=int(L/seg)
    for i in range(0,n,2):
        p=(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n);q=(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n);d.line([p,q],fill=(255,255,255),width=5)
dashed(eye,tgt)
yl=eye[1]+(tgt[1]-eye[1])*(eye[0]-left)/(eye[0]-tgt[0])
im.convert('RGB').save(os.path.join(KIT,'layouts','31 The weekend paper.png'));im.convert('RGB').resize((960,540)).save('/tmp/w31.png')
x0=dx;x1=left+pap.width+0.3*H
print('H',H,'paper',pap.size,'dough',dough.size,'scraper',scr.size,'scene',round((x1-x0)/H,2),'heads;',
      'sight line at the paper corner y',round(yl),'vs paper top',top,'clear' if yl<top-6 else 'BLOCKED','; paper bottom',top+pap.height,'counter',CT,'; paper',round(pap.width/cm),'x',round(pap.height/cm),'cm')
