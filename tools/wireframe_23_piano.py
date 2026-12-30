import numpy as np, math
from PIL import Image, ImageDraw
L=Image.open('/home/claude/posekit/layouts/23 Flour bag curls.png').convert('RGB'); A=np.asarray(L).copy()
mag=(A[:,:,0]>200)&(A[:,:,2]>200)&(A[:,:,1]<80); CT=int(np.where(mag[:,960])[0].min())
A[:CT,760:]=[0,255,0]; A[:760,700:760]=[0,255,0]                       # keep the 24 cm bowl on the left, clear the rest
im=Image.fromarray(A); d=ImageDraw.Draw(im)
NAVY=(31,41,74); WHITE=(250,250,248); BODY=(170,170,170); ARM=(140,140,140); HEAD=(150,150,150); FACE=(205,205,205); DARK=(70,70,70); HAND=(120,120,120)
PAPER=(245,242,232)
def rot(pts,c,ang):
    a=math.radians(ang); cx,cy=c
    return [(cx+(x-cx)*math.cos(a)+(y-cy)*math.sin(a), cy-(x-cx)*math.sin(a)+(y-cy)*math.cos(a)) for x,y in pts]
def limb(p,q,w,col=ARM):
    d.line([p,q],fill=col,width=w); r=w//2
    for x,y in (p,q): d.ellipse((x-r,y-r,x+r,y+r),fill=col)
# torso: leaning in towards the bowl on our left, shoulders forward and down, elbows wide
d.polygon([(960,CT),(1400,CT),(1430,700),(1350,590),(1180,560),(1040,580),(960,640),(900,760)],fill=BODY)
# arms: concert flourish, wrists lifted high above the keys, fingers dropping onto them
sl=(975,640); sr=(1360,600)
limb(sl,(880,800),86); limb((880,800),(1000,880),76); d.ellipse((960,860,1080,950),fill=HAND)      # right hand (no watch), our left
limb(sr,(1490,780),86); limb((1490,780),(1340,870),76); d.ellipse((1260,855,1380,945),fill=HAND)   # left hand (watch), our right
d.ellipse((1375,835,1420,880),fill=DARK)                                                         # watch on his left wrist
# head: true size (367 px), lowered and tipped towards the bowl, face turned to our left, eyebrows lifted
c=(1150,330); hang=12
oval=[(c[0]+145*math.cos(t),c[1]+183*math.sin(t)) for t in np.linspace(0,2*math.pi,80)]
d.polygon(rot(oval,c,hang),fill=HEAD)
face=[(c[0]-40+118*math.cos(t),c[1]+30+150*math.sin(t)) for t in np.linspace(0,2*math.pi,80)]
d.polygon(rot([(x,y) for x,y in face if y>c[1]-70]+[(c[0]+75,c[1]-70),(c[0]-155,c[1]-70)],c,hang),fill=FACE)
for gx in (-125,-20):
    g=rot([(c[0]+gx,c[1]+10),(c[0]+gx+80,c[1]+10),(c[0]+gx+80,c[1]+55),(c[0]+gx,c[1]+55)],c,hang); d.line(g+[g[0]],fill=DARK,width=7)
    e=rot([(c[0]+gx+18,c[1]+36)],c,hang)[0]; d.ellipse((e[0]-10,e[1]-10,e[0]+10,e[1]+10),fill=DARK)
    b=rot([(c[0]+gx+5,c[1]-30),(c[0]+gx+75,c[1]-42)],c,hang); d.line(b,fill=DARK,width=12)            # brows lifted
d.polygon(rot([(c[0]-60,c[1]+50),(c[0]-85,c[1]+105),(c[0]-50,c[1]+105)],c,hang),fill=(185,185,185))
d.polygon(rot([(c[0]-120,c[1]+115),(c[0]-10,c[1]+115),(c[0]-20,c[1]+137),(c[0]-110,c[1]+137)],c,hang),fill=DARK)
# the keyboard built into the counter: starts clear of the bowl, runs off the frame on our right
A2=np.asarray(im).copy(); A2[CT:]=A[CT:]; im=Image.fromarray(A2); d=ImageDraw.Draw(im)
x0=780; d.rectangle((x0-28,CT,1920,CT+96),fill=NAVY)
d.rectangle((x0,CT+6,1920,CT+80),fill=WHITE)
kw=2.3*16; x=x0; i=0
while x<1920:
    d.line([(x,CT+6),(x,CT+80)],fill=NAVY,width=2)
    if i%7 not in (2,6): d.rectangle((x+kw*0.65,CT+40,x+kw*1.35,CT+80),fill=NAVY)
    x+=kw; i+=1
# his hands come down onto the keys
for hc in ((1020,935),(1320,930)): d.ellipse((hc[0]-55,hc[1]-30,hc[0]+55,hc[1]+25),fill=HAND)
im.save('layout.png')
pv=im.copy(); dp=ImageDraw.Draw(pv); eye=rot([(c[0]-107,c[1]+36)],c,hang)[0]; tgt=(530,800)
for i in range(0,20,2):
    a0=i/20; a1=(i+1)/20
    dp.line([(eye[0]+(tgt[0]-eye[0])*a0,eye[1]+(tgt[1]-eye[1])*a0),(eye[0]+(tgt[0]-eye[0])*a1,eye[1]+(tgt[1]-eye[1])*a1)],fill=(255,0,0),width=6)
pv.save('23 piano wireframe preview.png'); pv.resize((960,540)).save('/tmp/wk.png')
