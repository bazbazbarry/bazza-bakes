from kit import *
import random, math, sys
dome_h=int(sys.argv[1])
im=Image.open('/tmp/t21x.jpg').convert('RGBA'); d=ImageDraw.Draw(im)
CT2=1294
d.rectangle((60,1000,720,CT2-1),fill=G); d.rectangle((60,CT2,720,1512),fill=M)
salt=Image.open('/home/claude/gem/library/approved-scenes/live/bazza-salt.png').convert('RGB')
bowl=from_navy(salt.crop((10,925,560,1265))); s=520/bowl.width; bowl=bowl.resize((520,int(bowl.height*s)),Image.LANCZOS)
bx,bb=110,1440; by=bb-bowl.height; im.alpha_composite(bowl,(bx,by))
cx,cy,rx,ry=bx+272*s,by+62*s,268*s+12,58*s+10
K=3; W,H=im.size
front=[(cx-rx*math.cos(math.radians(t)), cy+ry*math.sin(math.radians(t))) for t in range(0,181,3)]
dome=[(cx-rx*math.cos(math.radians(t)), cy-(ry+dome_h)*math.sin(math.radians(t))) for t in range(180,-1,-3)]
P=[(x*K,y*K) for x,y in front+dome]
mask=Image.new('L',(W*K,H*K),0); ImageDraw.Draw(mask).polygon(P,fill=255)
cap=Image.new('RGBA',(W*K,H*K),(255,255,255,255)); g=ImageDraw.Draw(cap)
spots=[(-0.78,-0.3),(-0.4,-0.68),(0.05,-0.82),(0.47,-0.66),(0.82,-0.3),(-0.58,0.12),(-0.17,-0.2),(0.28,-0.25),(0.64,0.12),(-0.95,0.4),(-0.3,0.55),(0.12,0.28),(0.5,0.6),(0.97,0.35)]
for (u,v) in spots:
    x=cx+u*rx; y=cy+v*(ry+dome_h*0.8)
    r=36+8*(v+1)/2
    g.ellipse([(x-r)*K,(y-r*0.62)*K,(x+r)*K,(y+r*0.62)*K],fill=INK+(255,))
for (u,v,a0,a1) in [(-0.45,-0.42,200,255),(0.2,-0.48,285,335),(0.6,-0.1,300,350),(-0.05,0.1,185,235),(-0.75,0.05,250,300)]:
    x=cx+u*rx; y=cy+v*(ry+dome_h)
    g.arc([(x-45)*K,(y-18)*K,(x+45)*K,(y+18)*K],a0,a1,fill=INK+(255,),width=3*K)
capl=Image.new('RGBA',(W*K,H*K),(0,0,0,0)); capl.paste(cap,(0,0),mask)
g=ImageDraw.Draw(capl); g.line(P+[P[0]],fill=INK+(255,),width=6*K)
for i in range(0,len(front)-1):
    (x0,y0),(x1,y1)=front[i],front[i+1]; mx,my=(x0+x1)/2,(y0+y1)/2+9
    g.line([(x0*K,y0*K),(mx*K,my*K),(x1*K,y1*K)],fill=INK+(255,),width=4*K)
im.alpha_composite(capl.resize((W,H),Image.LANCZOS))
d=ImageDraw.Draw(im); random.seed(4)
for i in range(160):
    x=random.gauss(860,95); y=random.uniform(1320,1470); rr=random.uniform(3,9)
    d.ellipse((x-rr,y-rr*0.6,x+rr,y+rr*0.6),fill=(250,250,245),outline=INK)
for (x,y,w) in [(760,1400,52),(910,1440,40),(860,1350,34),(990,1395,30)]:
    d.ellipse((x-w,y-w*0.45,x+w,y+w*0.45),fill=(240,236,225),outline=INK,width=4)
d.polygon([(1015,1290),(1090,1240),(1230,1215),(1290,1260),(1280,1340),(1180,1370),(1040,1360)],fill=(160,160,160))
im.convert('RGB').save('/tmp/c21y_full.jpg',quality=92)
im.convert('RGB').crop((40,900,1400,1512)).save('/tmp/c21y_b.jpg')
