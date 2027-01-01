"""#36 It floats: a party for the jar (Baz 1 Jan: the party horn idea; watch hand holds the horn; him left, jar right).
True scale: head 23 cm; his hat 20 cm; the jar 14 cm with its 9 cm hat; the float glass 10 cm; the horn about 35 cm blown out.
He stands left of the middle, three-quarters on to our right, leaning in towards the jar, blowing the horn straight out at it.
Left arm (the watch, our right, nearer the jar) holds the horn's mouthpiece at his lips; right arm (our left) rests on the counter.
Props come from Final props 10 Party and the Master Kilner jar; the glass is the float test's plain tumbler."""
import os,sys,math
import numpy as np
from PIL import Image,ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import rig, build_prompt as bp
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PR=os.path.join(KIT,'library/props')
W,Hh=1920,1080;CT=round(Hh*0.86);H=round(0.30*Hh*rig.PLAN_SCALE);cm=H/23.0
NAVY=(22,34,71,255);WHITE=(255,255,255,255)
def keyed(im):
    a=np.array(im.convert('RGB')).astype(int);r,g,b=a[...,0],a[...,1],a[...,2];sp=np.clip(g-np.maximum(r,b),0,None)
    al=np.clip(1-sp/110,0,1);al[(g>170)&(r<130)&(b<130)]=0;a[...,1]-=sp
    return Image.fromarray(np.dstack([np.clip(a,0,255),al*255]).astype(np.uint8),'RGBA')
def sprite(sheet,i):
    bx=bp.items(sheet)[i];k=keyed(Image.open(os.path.join(PR,sheet+'.jpg')).crop(bx));a=np.array(k)[...,3]>40;ys,xs=np.where(a)
    return k.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def size(im,w=None,h=None):
    s=(w/im.width) if w else (h/im.height);return im.resize((max(1,round(im.width*s)),max(1,round(im.height*s))),Image.LANCZOS)
def no_elastic(hat):   # keep only the cone and pompom: the elastic loop hangs below the cone's base line
    a=np.array(hat);al=a[...,3]>40;rows=al.sum(1);w=hat.width
    # the cone's base is the widest solid row; below it only the thin loop remains
    fill=[al[y].sum() for y in range(hat.height)]
    base=max(range(hat.height),key=lambda y: fill[y])
    a[base+6:,...,3]=0;out=Image.fromarray(a);bb=out.getbbox();return out.crop(bb)
im=Image.new('RGBA',(W,Hh),(0,255,0,255));d=ImageDraw.Draw(im);d.rectangle((0,CT,W,Hh),fill=(255,0,255,255))
fig=rig.figure(d,(640,CT+round(0.12*H)),H,view='three_quarter',lean=-12,turn_face=-1)
ls,rs,hc=fig['ls'],fig['rs'],fig['head']
mouth=(hc[0]+0.24*H,hc[1]+0.30*H); eye=(hc[0]+0.2*H,hc[1]+0.02*H)
# his hat: tipped a little back and to our left, sitting on top of his head
hat=no_elastic(sprite('Final props 10 Party',3));hat=size(hat,h=20*cm)
hat=hat.rotate(-8,expand=True,resample=Image.BICUBIC);im.alpha_composite(hat,(round(hc[0]-hat.width/2-0.05*H),round(hc[1]-0.5*H-hat.height+0.16*H)))
# the horn, blown out straight from his lips to just short of the jar's hat
horn=sprite('Final props 10 Party',1);horn=size(horn,w=35*cm);ang=-27     # angled down at the jar's hat on the counter
horn=horn.rotate(ang,expand=True,resample=Image.BICUBIC)
hx,hy=round(mouth[0]-0.05*H),round(mouth[1]-0.18*H)      # the rotated horn's mouthpiece end sits at his lips
# the jar and its hat, standing on the counter where the horn points
jar=Image.open(os.path.join(PR,'Master Kilner jar.png')).convert('RGBA');jar=jar.crop(jar.getbbox());jar=size(jar,h=14*cm)
tip=(hx+horn.width-0.2*H,hy+horn.height-0.05*H)
jx=round(tip[0]-jar.width*0.35);jy=CT+round(1.4*cm)-jar.height
im.alpha_composite(jar,(jx,jy))
jh=no_elastic(sprite('Final props 10 Party',5));jh=size(jh,h=9*cm);im.alpha_composite(jh,(round(jx+jar.width/2-jh.width/2),round(jy-jh.height+1.2*cm)))
# the float glass beside the jar, on our right: the plain tumbler, two thirds full, the starter blob floating at the top
gw,gh=7.5*cm,10*cm;gx=jx+jar.width+round(3*cm);gy=CT+round(1.4*cm)-gh
g=[(gx,gy),(gx+gw,gy),(gx+gw*0.9,gy+gh),(gx+gw*0.1,gy+gh)]
d=ImageDraw.Draw(im);d.polygon(g,fill=WHITE,outline=NAVY,width=4)
wl=gy+gh*0.34;d.line((gx+gw*0.03,wl,gx+gw*0.97,wl),fill=NAVY,width=3)
bx0,by0=gx+gw*0.3,wl-0.9*cm;d.ellipse((bx0,by0,bx0+gw*0.42,by0+1.6*cm),fill=WHITE,outline=NAVY,width=3)   # the blob, bobbing half out of the water
# his left arm (the watch, our right): elbow out and down, the hand at the mouthpiece just below his lips
lh=(mouth[0]+0.2*H,mouth[1]+0.1*H)
def ik(s_,h_,a,b,out=1):
    dx,dy=h_[0]-s_[0],h_[1]-s_[1];L=min(a+b-1,math.hypot(dx,dy));t=math.atan2(dy,dx);c=math.acos((a*a+L*L-b*b)/(2*a*L))
    return (s_[0]+a*math.cos(t+out*c),s_[1]+a*math.sin(t+out*c))
el=(lh[0]+0.55*H,lh[1]+0.85*H)   # elbow forward and down, under the horn, the forearm rising to his lips like lifting a drink
print('upper arm',round(math.dist(rs,el)/H,2),'forearm',round(math.dist(el,lh)/H,2),'(rig',rig.P['upper_arm'],rig.P['forearm'],')','shoulder',[round(v) for v in rs])
rig.limb(d,rs,el,rig.P['upper_t']*H,rig.ARM);rig.limb(d,el,lh,rig.P['fore_t']*H,rig.ARM)
im.alpha_composite(horn,(hx,hy));d=ImageDraw.Draw(im)
d.ellipse((lh[0]-0.14*H,lh[1]-0.11*H,lh[0]+0.14*H,lh[1]+0.11*H),fill=rig.HAND)
wx,wy=lh[0]-0.05*H,lh[1]+0.2*H;d.ellipse((wx-0.09*H,wy-0.09*H,wx+0.09*H,wy+0.09*H),fill=rig.DARK)
# his right arm (our left): forearm resting along the counter edge, hand flat on the counter in front of him
re_=(ls[0]-0.1*H,CT-0.05*H);rh=(ls[0]+0.55*H,CT+0.1*H)
rig.limb(d,ls,re_,rig.P['upper_t']*H,rig.ARM);rig.limb(d,re_,rh,rig.P['fore_t']*H,rig.ARM)
d.ellipse((rh[0]-0.16*H,rh[1]-0.07*H,rh[0]+0.16*H,rh[1]+0.07*H),fill=rig.HAND)
im.convert('RGB').save(os.path.join(KIT,'layouts','36 Party for the jar.png'))
print('H',H,'cm',round(cm,2),'hat',hat.size,'horn',horn.size,'jar',jar.size,'jar hat',jh.size,
      'scene',round((gx+gw-(ls[0]-0.3*H))/H,2),'heads wide; horn tip x',hx+horn.width,'jar x',jx)
