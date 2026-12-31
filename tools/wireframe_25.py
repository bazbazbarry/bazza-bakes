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
# 22:18 (Baz chose option two after five takes failed on the hug): the classic asleep at a desk. He sits on a bar stool facing the
# counter, turned only slightly to our left; forearms folded flat on the pillow, elbows out to the sides; his head down on his
# arms, cheek on his forearm, face turned to us three-quarters. The panda sits upright on the counter beside him on our left, his
# right hand resting on its foot. Nothing is wrapped round anything. Standing things stand inside the counter strip, never on its edge.
im.alpha_composite(pil,(1150-pil.width//2,CT+24-pil.height))
back=[(930,CT),(950,700),(1030,605),(1150,578),(1275,605),(1355,700),(1375,CT)]       # shoulders and back, 1.35 heads wide
d.polygon(back,fill=rig.BODY)
# upper arms down from his shoulders to the elbows out on the pillow; forearms folded one over the other in front
le,re=(905,840),(1400,840)
rig.limb(d,(1000,650),le,rig.P['upper_t']*H,rig.ARM);rig.limb(d,(1300,650),re,rig.P['upper_t']*H,rig.ARM)
rig.limb(d,le,(1250,850),rig.P['fore_t']*H,rig.ARM)                                    # his right forearm (no watch), underneath
rig.limb(d,re,(1040,820),rig.P['fore_t']*H,rig.ARM)                                    # his left forearm (watch) on top
wx,wy=(1110,826);d.ellipse((wx-0.09*H,wy-0.09*H,wx+0.09*H,wy+0.09*H),fill=rig.DARK)
hc=(1150,CT-235)
head=Image.new('RGBA',(int(H*1.4),int(H*1.4)),(0,0,0,0));hd=ImageDraw.Draw(head);c=head.width/2;hw=rig.P['head_w']*H/2
hd.ellipse((c-hw,c-H/2,c+hw,c+H/2),fill=rig.HEAD);hd.ellipse((c-hw*0.8,c-H*0.12,c+hw*0.8,c+H*0.48),fill=rig.FACE)
hd.polygon([(c-hw*0.85,c-H*0.13),(c+hw*0.85,c-H*0.05),(c+hw*0.85,c+H*0.08),(c-hw*0.85,c+H*0.0)],fill=(28,33,70))
head=head.rotate(38,resample=Image.BICUBIC);im.alpha_composite(head,(int(hc[0]-head.width/2),int(hc[1]-head.height/2)));d=ImageDraw.Draw(im)
pan=size(keyed(Image.open(os.path.join(PR,'Panda (his KLAPPAR).png')).crop((300,220,1230,1320))),h=32*cm)
im.alpha_composite(pan,(900-pan.width,CT+30-pan.height));d=ImageDraw.Draw(im)       # sitting up on the counter beside him
clk=size(sprite('Final props 2 Kitchen kit',4),w=7*cm*1.12).transpose(Image.FLIP_LEFT_RIGHT);im.alpha_composite(clk,(330,CT+30-clk.height))
pan_size=pan.size
im.convert('RGB').save(os.path.join(KIT,'layouts','25 Asleep at the counter.png'));im.convert('RGB').resize((960,540)).save('/tmp/w25.png')
print('H',H,'pillow',pil.size,'panda',pan_size,'clock',clk.size)
