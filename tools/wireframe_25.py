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
px0=1180-pil.width//2;im.alpha_composite(pil,(px0,CT+18-pil.height))
d=ImageDraw.Draw(im)
# him, from behind the pillow: sitting on his stool behind the counter, folded forward, his back a hump rising behind his head
# and falling away to our right behind the counter
back=[(1230,770),(1290,680),(1360,630),(1470,625),(1560,665),(1620,760),(1650,CT),(1290,CT),(1250,820)]   # take 2 (Baz): low and compact, he SITS; hips below the counter
d.polygon(back,fill=rig.BODY)
# his head laid on its side, sunk into the pillow: crown to our left, chin to our right, face towards us, cheek on the pillow
hc=(1120,CT-150)
head=Image.new('RGBA',(int(H*1.4),int(H*1.4)),(0,0,0,0));hd=ImageDraw.Draw(head);c=head.width/2;hw=rig.P['head_w']*H/2
hd.ellipse((c-hw,c-H/2,c+hw,c+H/2),fill=rig.HEAD);hd.ellipse((c-hw*0.8,c-H*0.12,c+hw*0.8,c+H*0.48),fill=rig.FACE)
hd.polygon([(c-hw*0.85,c-H*0.13),(c+hw*0.85,c-H*0.05),(c+hw*0.85,c+H*0.08),(c-hw*0.85,c+H*0.0)],fill=(28,33,70))   # the mask, askew
head=head.rotate(84,resample=Image.BICUBIC);im.alpha_composite(head,(int(hc[0]-head.width/2),int(hc[1]-head.height/2)))
d=ImageDraw.Draw(im)
# the panda: lying on its back on the pillow, tucked under his chin, its head up by his chin
pan=size(keyed(Image.open(os.path.join(PR,'Panda (his KLAPPAR).png')).crop((300,220,1230,1320))),h=32*cm).rotate(80,expand=True,resample=Image.BICUBIC)
a_=np.array(pan)[...,3]>40;ys,xs=np.where(a_);pan=pan.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
im.alpha_composite(pan,(1240,CT+16-pan.height));d=ImageDraw.Draw(im)
# far arm (his right, no watch): from his far shoulder over the top of the panda, the hand cupping the back of its head
fs=(1380,650);fe=(1580,690);fh=(1560,800)
rig.limb(d,fs,fe,rig.P['upper_t']*H,rig.ARM);rig.limb(d,fe,fh,rig.P['fore_t']*H,rig.ARM)
d.ellipse((fh[0]-0.15*H,fh[1]-0.1*H,fh[0]+0.15*H,fh[1]+0.1*H),fill=rig.HAND)
# near arm (his left, the watch): from his near shoulder down round the front of the panda, the hand on its tummy
ns=(1530,760);ne=(1650,905);nh=(1470,905)
rig.limb(d,ns,ne,rig.P['upper_t']*H,rig.ARM);rig.limb(d,ne,nh,rig.P['fore_t']*H,rig.ARM)
wx,wy=ne[0]+(nh[0]-ne[0])*0.72,ne[1]+(nh[1]-ne[1])*0.72;d.ellipse((wx-0.09*H,wy-0.09*H,wx+0.09*H,wy+0.09*H),fill=rig.DARK)
d.ellipse((nh[0]-0.15*H,nh[1]-0.1*H,nh[0]+0.15*H,nh[1]+0.1*H),fill=rig.HAND)
# the clock on the counter just past the top of his head, ten past ten at night
clk=size(sprite('Final props 2 Kitchen kit',4),w=7*cm*1.12).transpose(Image.FLIP_LEFT_RIGHT)   # the angled view, mirrored: face turned a little towards him (Baz)
im.alpha_composite(clk,(700,CT+6-clk.height))   # three quarters of its width further left again (Baz: nothing else is on the left)
pan_size=pan.size
im.convert('RGB').save(os.path.join(KIT,'layouts','25 Asleep at the counter.png'));im.convert('RGB').resize((960,540)).save('/tmp/w25.png')
print('H',H,'pillow',pil.size,'panda',pan_size,'clock',clk.size)
