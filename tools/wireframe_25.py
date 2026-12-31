"""#25 Asleep at the counter, redrawn 31 Dec with Baz (take 1 read as swimming: upright head, an arm out of his back, a random
upright pillow). True scale at THE STAGE size. Story: the dough is in the fridge overnight, nothing to do till morning, so he is
out cold where he sat: head on its side, sunk into one waffle pillow on the counter, eye mask askew, hugging his panda (his own
old IKEA KLAPPAR, 32 cm) in both arms under his chin; his alarm clock (7 cm) on the counter by his face at ten past ten at night.
No back pillow, no throw. Each arm comes from its own shoulder and wraps round the panda in front of him."""
import os,sys,math
import numpy as np
from PIL import Image,ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import rig, build_prompt as bp
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PR=os.path.join(KIT,'library/props')
W,Hh=1920,1080;CT=round(Hh*0.86);H=round(0.30*Hh*rig.PLAN_SCALE);cm=H/23.0
def keyed(im):
    a=np.array(im.convert('RGB')).astype(int);r,g,b=a[...,0],a[...,1],a[...,2];sp=np.clip(g-np.maximum(r,b),0,None)
    al=np.clip(1-sp/110,0,1);al[(g>170)&(r<130)&(b<130)]=0;a[...,1]-=sp
    return Image.fromarray(np.dstack([np.clip(a,0,255),al*255]).astype(np.uint8),'RGBA')
def sprite(sheet,i,frac=None):
    bx=bp.items(sheet)[i];im=Image.open(os.path.join(PR,sheet+'.jpg')).crop(bx)
    if frac: im=im.crop((0,int(im.height*frac[0]),im.width,int(im.height*frac[1])))
    k=keyed(im);a=np.array(k)[...,3]>40;ys,xs=np.where(a);return k.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def size(im,w=None,h=None):
    s=(w/im.width) if w else (h/im.height);return im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
im=Image.new('RGBA',(W,Hh),(0,255,0,255));ImageDraw.Draw(im).rectangle((0,CT,W,Hh),fill=(255,0,255,255))
# one pillow lying flat on the counter, squashed down where his head sinks in
pil=size(sprite('Final props 4 Rest moments',0,(0.46,1.0)),w=45*cm);pil=pil.resize((pil.width,int(pil.height*0.85)))

d=ImageDraw.Draw(im)
# 22:08 rework (take 3 lay along the counter like a bed): he SITS facing us, asleep at the counter like at a desk. Seen from the
# front: his shoulders hunched up behind his head, his head down with its cheek on the pillow, face turned in profile to our left,
# the top of his head towards us; both forearms on the counter in front of him, round the panda tucked under his chin on our left.
# 22:19 (Baz: keep the hug): the classic asleep-at-a-desk body, hugging the panda like a cushion. He sits on a bar stool facing
# the counter, turned slightly to our left; the panda lies on its back on the pillow in front of him; both his arms wrap round it,
# elbows on the counter either side, forearms meeting across its tummy; his head rests on top of the panda, cheek squashed into it,
# face three-quarters to us. One simple hug, every limb with one job.
im.alpha_composite(pil,(1150-pil.width//2,CT+24-pil.height))
back=[(920,CT),(940,640),(1030,540),(1160,510),(1290,540),(1375,640),(1395,CT)]
d.polygon(back,fill=rig.BODY)
le,re=(890,885),(1420,885)
rig.limb(d,(990,600),le,rig.P['upper_t']*H,rig.ARM);rig.limb(d,(1330,600),re,rig.P['upper_t']*H,rig.ARM)
pan=size(keyed(Image.open(os.path.join(PR,'Panda (his KLAPPAR).png')).crop((300,220,1230,1320))),h=32*cm).rotate(80,expand=True,resample=Image.BICUBIC)
a_=np.array(pan)[...,3]>40;ys,xs=np.where(a_);pan=pan.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1));pan=pan.resize((pan.width,int(pan.height*0.8)))
im.alpha_composite(pan,(1150-pan.width//2,CT-6-pan.height));d=ImageDraw.Draw(im)
hc=(1185,CT-300)
head=Image.new('RGBA',(int(H*1.4),int(H*1.4)),(0,0,0,0));hd=ImageDraw.Draw(head);c=head.width/2;hw=rig.P['head_w']*H/2
hd.ellipse((c-hw,c-H/2,c+hw,c+H/2),fill=rig.HEAD);hd.ellipse((c-hw*0.8,c-H*0.12,c+hw*0.8,c+H*0.48),fill=rig.FACE)
hd.polygon([(c-hw*0.85,c-H*0.13),(c+hw*0.85,c-H*0.05),(c+hw*0.85,c+H*0.08),(c-hw*0.85,c+H*0.0)],fill=(28,33,70))
head=head.rotate(40,resample=Image.BICUBIC);im.alpha_composite(head,(int(hc[0]-head.width/2),int(hc[1]-head.height/2)));d=ImageDraw.Draw(im)
rig.limb(d,le,(1180,860),rig.P['fore_t']*H,rig.ARM)                                    # his right forearm (no watch) round the front
rig.limb(d,re,(1110,880),rig.P['fore_t']*H,rig.ARM)                                    # his left forearm (watch) round the front, over it
d.ellipse((1180-0.15*H,860-0.1*H,1180+0.15*H,860+0.1*H),fill=rig.HAND);d.ellipse((1110-0.15*H,880-0.1*H,1110+0.15*H,880+0.1*H),fill=rig.HAND)
wx,wy=(1200,881);d.ellipse((wx-0.09*H,wy-0.09*H,wx+0.09*H,wy+0.09*H),fill=rig.DARK)
clk=size(sprite('Final props 2 Kitchen kit',4),w=7*cm*1.12).transpose(Image.FLIP_LEFT_RIGHT);im.alpha_composite(clk,(560,CT+30-clk.height))
pan_size=pan.size
im.convert('RGB').save(os.path.join(KIT,'layouts','25 Asleep at the counter.png'));im.convert('RGB').resize((960,540)).save('/tmp/w25.png')
print('H',H,'pillow',pil.size,'panda',pan_size,'clock',clk.size)
