import numpy as np, math
from PIL import Image, ImageDraw
L=Image.open('/home/claude/posekit/layouts/23 Flour bag curls.png').convert('RGB'); A=np.asarray(L).copy()
mag=(A[:,:,0]>200)&(A[:,:,2]>200)&(A[:,:,1]<80); CT=int(np.where(mag[:,960])[0].min())
A[:CT,760:]=[0,255,0]                      # keep the bowl, clear the old figure
im=Image.fromarray(A); d=ImageDraw.Draw(im)
BODY=(170,170,170); ARM=(140,140,140); HEAD=(150,150,150); FACE=(205,205,205); DARK=(70,70,70); HAND=(120,120,120)
CREAM=(240,236,226); BAND=(222,214,200)
def limb(p,q,w,col):
    d.line([p,q],fill=col,width=w); r=w//2
    for x,y in (p,q): d.ellipse((x-r,y-r,x+r,y+r),fill=col)
def rot(pts,c,ang):
    a=math.radians(ang); cx,cy=c
    return [(cx+(x-cx)*math.cos(a)+(y-cy)*math.sin(a), cy-(x-cx)*math.sin(a)+(y-cy)*math.cos(a)) for x,y in pts]
# torso: broad, chest puffed, standing tall a little right of the middle, turned slightly to our left
d.polygon([(1080,CT),(1530,CT),(1560,560),(1500,470),(1330,440),(1170,450),(1040,500),(1010,600)],fill=BODY)
# left arm (our right, watch): the other curl, lowered halfway: elbow tucked by his side, forearm level out to our right
limb((1500,500),(1555,790),90,ARM); d.ellipse((1490,560,1600,720),fill=(155,155,155))
limb((1555,790),(1665,800),80,ARM)
bc2=(1690,742); d.polygon([(bc2[0]-176,bc2[1]-64),(bc2[0]+176,bc2[1]-64),(bc2[0]+176,bc2[1]+64),(bc2[0]-176,bc2[1]+64)],fill=CREAM)
d.polygon([(bc2[0]+132,bc2[1]-64),(bc2[0]+176,bc2[1]-64),(bc2[0]+176,bc2[1]+64),(bc2[0]+132,bc2[1]+64)],fill=BAND)
d.ellipse((1635,760,1745,860),fill=HAND); d.ellipse((1585,775,1630,820),fill=DARK)   # fist under the second bag, watch at the wrist
# right arm (our left, no watch): bicep curl, elbow tucked in low by his side, forearm upright, fist up by his shoulder
sh=(1060,520); el=(985,800); fist=(900,520)
limb(sh,el,92,ARM); d.ellipse((960,560,1075,720),fill=(155,155,155))          # flexed bicep bulge
limb(el,fist,82,ARM)
# flour bag lying on its side across his upturned palm like a dumbbell, 22 cm long (352 px), about 8 cm deep
bc=(900,452); bw,bh=352,128
bag=[(bc[0]-bw/2,bc[1]-bh/2),(bc[0]+bw/2,bc[1]-bh/2),(bc[0]+bw/2,bc[1]+bh/2),(bc[0]-bw/2,bc[1]+bh/2)]
d.polygon(bag,fill=CREAM); d.polygon([(bc[0]-bw/2,bc[1]-bh/2),(bc[0]-bw/2+44,bc[1]-bh/2),(bc[0]-bw/2+44,bc[1]+bh/2),(bc[0]-bw/2,bc[1]+bh/2)],fill=BAND)
d.ellipse((fist[0]-55,fist[1]-40,fist[0]+55,fist[1]+60),fill=HAND)            # fist under the bag, palm up
# head: true size (367 px tall), chin up, turned to our left towards the bag
c=(1255,265); hang=-6
oval=[(c[0]+145*math.cos(t),c[1]+183*math.sin(t)) for t in np.linspace(0,2*math.pi,80)]
d.polygon(rot(oval,c,hang),fill=HEAD)
face=[(c[0]-35+118*math.cos(t),c[1]+30+150*math.sin(t)) for t in np.linspace(0,2*math.pi,80)]
d.polygon(rot([(x,y) for x,y in face if y>c[1]-70]+[(c[0]+80,c[1]-70),(c[0]-150,c[1]-70)],c,hang),fill=FACE)
for gx in (-120,-12):
    g=rot([(c[0]+gx,c[1]+10),(c[0]+gx+80,c[1]+10),(c[0]+gx+80,c[1]+55),(c[0]+gx,c[1]+55)],c,hang); d.line(g+[g[0]],fill=DARK,width=7)
    e=rot([(c[0]+gx+22,c[1]+32)],c,hang)[0]; d.ellipse((e[0]-10,e[1]-10,e[0]+10,e[1]+10),fill=DARK)
d.polygon(rot([(c[0]-55,c[1]+50),(c[0]-80,c[1]+105),(c[0]-45,c[1]+105)],c,hang),fill=(185,185,185))
d.polygon(rot([(c[0]-115,c[1]+115),(c[0]-5,c[1]+115),(c[0]-15,c[1]+137),(c[0]-105,c[1]+137)],c,hang),fill=DARK)
d.chord(rot([(c[0]-110,c[1]+120)],c,hang)[0]+rot([(c[0]-5,c[1]+175)],c,hang)[0],0,180,fill=(240,240,240))  # big grin
A2=np.asarray(im).copy(); A2[CT:]=A[CT:]; im=Image.fromarray(A2)
im.save('layout.png')
pv=im.copy(); dp=ImageDraw.Draw(pv); eye=rot([(c[0]-98,c[1]+32)],c,hang)[0]; tgt=(905,452)
for i in range(0,20,2):
    a0=i/20; a1=(i+1)/20
    dp.line([(eye[0]+(tgt[0]-eye[0])*a0,eye[1]+(tgt[1]-eye[1])*a0),(eye[0]+(tgt[0]-eye[0])*a1,eye[1]+(tgt[1]-eye[1])*a1)],fill=(255,0,0),width=6)
pv.save('preview.png'); pv.resize((960,540)).save('/tmp/w23.png')
