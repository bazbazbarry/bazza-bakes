"""#36 It floats, redrawn 1 Jan 22:50 (Baz chose the crouch after take 1 stood upright and polite, 'not Bean enough').
He ducks right down behind the counter on the left so his eyes are level with the jar, chin just above the counter edge, and
blows the horn straight across at the jar's tiny hat. True scale as before: head 23 cm, his hat 16, jar 14 with a 7 cm hat,
glass 10, horn 30. Right hand (our left) grips the counter edge by his chin; left hand (watch, our right) holds the horn at his lips."""
import os,sys,math
import numpy as np
from PIL import Image,ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import rig, wireframe_36 as w   # reuses its sprites, sizes and the no-elastic hats (it redraws the old plan to ALT on import)
KIT=w.KIT;PR=w.PR;W,Hh,CT,H,cm=w.W,w.Hh,w.CT,w.H,w.cm;P=rig.P;DARK=rig.DARK
im=Image.new('RGBA',(W,Hh),(0,255,0,255));d=ImageDraw.Draw(im);d.rectangle((0,CT,W,Hh),fill=(255,0,255,255))
chin=(700,CT-round(0.32*H)); tilt=-10          # head tipped a little towards the jar
hc=(chin[0]+0.06*H,chin[1]-H/2)
d.polygon([(chin[0]-300,CT+5),(chin[0]-230,chin[1]+45),(chin[0]+150,chin[1]+40),(chin[0]+250,CT+5)],fill=rig.BODY)   # shoulders hunched up
oval=[(hc[0]+P['head_w']/2*H*math.cos(t),hc[1]+H/2*math.sin(t)) for t in np.linspace(0,2*math.pi,80)];d.polygon(oval,fill=rig.HEAD)
fx=hc[0]+0.12*H;d.ellipse((fx-0.3*H,hc[1]-0.12*H,fx+0.3*H,hc[1]+0.48*H),fill=rig.FACE)   # face turned to our right
eye=(hc[0]+0.2*H,hc[1]+0.05*H);mouth=(hc[0]+0.26*H,hc[1]+0.33*H)
hat=w.no_elastic(w.sprite('Final props 10 Party',1));hat=w.size(hat,h=16*cm).rotate(8,expand=True,resample=Image.BICUBIC)
im.alpha_composite(hat,(round(hc[0]-hat.width/2-0.08*H),round(hc[1]-0.5*H-hat.height+0.2*H)))
# the jar and its hat on the counter to the right, its hat about level with his eyes
jar=Image.open(os.path.join(PR,'Master Kilner jar.png')).convert('RGBA');jar=jar.crop(jar.getbbox());jar=w.size(jar,h=14*cm)
horn=w.sprite('Final props 10 Party',5);horn=w.size(horn,w=30*cm);ang=4   # a touch up, straight at the jar's hat
horn=horn.rotate(ang,expand=True,resample=Image.BICUBIC)
hx,hy=round(mouth[0]-0.05*H),round(mouth[1]-horn.height+0.12*H)
jx=round(hx+horn.width+1.5*cm);jy=CT+round(1.4*cm)-jar.height;im.alpha_composite(jar,(jx,jy))
jh=w.no_elastic(w.sprite('Final props 10 Party',3));jh=w.size(jh,h=7*cm);im.alpha_composite(jh,(round(jx+jar.width/2-jh.width/2),round(jy-jh.height+1.2*cm)))
gl=Image.open(os.path.join(PR,'Float glass (floating).png')).convert('RGBA');gl=w.size(gl,h=10*cm)
im.alpha_composite(gl,(jx+jar.width+round(3*cm),CT+round(1.4*cm)-gl.height));d=ImageDraw.Draw(im)
# left arm (watch, our right): forearm rising from behind the counter to the horn at his lips
lh=(mouth[0]+0.2*H,mouth[1]+0.06*H);base=(lh[0]+0.15*H,CT+8)
d.line([base,lh],fill=rig.ARM,width=round(P['fore_t']*H))
im.alpha_composite(horn,(hx,hy));d=ImageDraw.Draw(im)
d.ellipse((lh[0]-0.14*H,lh[1]-0.11*H,lh[0]+0.14*H,lh[1]+0.11*H),fill=rig.HAND)
wx,wy=lh[0]+0.06*H,lh[1]+0.24*H;d.ellipse((wx-0.09*H,wy-0.09*H,wx+0.09*H,wy+0.09*H),fill=DARK)   # watch
# right arm (our left): hand gripping the counter edge beside his chin, fingers over the edge
rw=(chin[0]-0.55*H,CT-0.1*H);d.line([(rw[0]-0.1*H,CT+40),rw],fill=rig.ARM,width=round(P['fore_t']*H))
d.ellipse((rw[0]-0.17*H,CT-0.12*H,rw[0]+0.17*H,CT+0.1*H),fill=rig.HAND)
im.convert('RGB').save(os.path.join(KIT,'layouts','36 Party for the jar.png'))
print('eye y',round(eye[1]),'jar hat top',round(jy-jh.height+1.2*cm),'mouth y',round(mouth[1]),'horn tip',hx+horn.width,'jar x',jx)
