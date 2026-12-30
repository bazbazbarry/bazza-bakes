import numpy as np, math, sys
from PIL import Image, ImageDraw
L=Image.open('/home/claude/posekit/layouts/22 Therapy book.png').convert('RGB'); A=np.asarray(L).copy()
H,W,_=A.shape
mag=(A[:,:,0]>200)&(A[:,:,2]>200)&(A[:,:,1]<80); CT=int(np.where(mag[:,960])[0].min())
A[:CT,880:]=[0,255,0]                       # clear the old figure, keep bowl and jar
im=Image.fromarray(A); d=ImageDraw.Draw(im)
BODY=(170,170,170); ARM=(140,140,140); HEAD=(150,150,150); FACE=(205,205,205); DARK=(70,70,70); BOOK=(74,109,92); BOOK2=(60,90,75); LABEL=(255,233,200)
def rot(pts,c,ang):
    a=math.radians(ang); cx,cy=c
    return [(cx+(x-cx)*math.cos(a)+(y-cy)*math.sin(a), cy-(x-cx)*math.sin(a)+(y-cy)*math.cos(a)) for x,y in pts]
def limb(p,q,w,col):
    d.line([p,q],fill=col,width=w); r=w//2
    for x,y in (p,q): d.ellipse((x-r,y-r,x+r,y+r),fill=col)
P=dict(hx=1060,hy=420,hang=20, bcx=1240,bcy=745,bang=22, sh=(915,700), sr=(1400,640), elR=(985,860), elL=(1610,720), handL=(1160,455))
# torso leaning forward to our left: shoulders lower and left of the waist, torso foreshortened
torso=[(1080,CT),(1440,CT),(1450,720),P['sr'],(1190,610),(1060,625),P['sh'],(890,800)]
d.polygon(torso,fill=BODY)
# head: oval 290 x 367 (true size), rolled towards the jar
c=(P['hx'],P['hy'])
oval=[(c[0]+145*math.cos(t),c[1]+183*math.sin(t)) for t in np.linspace(0,2*math.pi,80)]
d.polygon(rot(oval,c,P['hang']),fill=HEAD)
face=[(c[0]-40+120*math.cos(t),c[1]+40+140*math.sin(t)) for t in np.linspace(0,2*math.pi,80)]
d.polygon(rot([(x,y) for x,y in face if y>c[1]-60]+[(c[0]+115,c[1]-60),(c[0]-135,c[1]-60)],c,P['hang']),fill=FACE)
# glasses low on the nose, eyes peering over them, pupils low and to our left
for gx in (-112,-8):
    g=rot([(c[0]+gx,c[1]+48),(c[0]+gx+70,c[1]+48),(c[0]+gx+70,c[1]+92),(c[0]+gx,c[1]+92)],c,P['hang']); d.line(g+[g[0]],fill=DARK,width=7)
    e=rot([(c[0]+gx+20,c[1]+40)],c,P['hang'])[0]; d.ellipse((e[0]-11,e[1]-9,e[0]+11,e[1]+9),fill=DARK)
nose=rot([(c[0]-48,c[1]+60),(c[0]-72,c[1]+118),(c[0]-40,c[1]+118)],c,P['hang']); d.polygon(nose,fill=(185,185,185))
mo=rot([(c[0]-105,c[1]+128),(c[0]-5,c[1]+128),(c[0]-15,c[1]+150),(c[0]-95,c[1]+150)],c,P['hang']); d.polygon(mo,fill=DARK)
# left arm (our right, watch): elbow out and down, forearm up to his glasses
limb(P['sr'],P['elL'],80,ARM); limb(P['elL'],P['handL'],70,ARM)
# right arm (our left): elbow low by his side, hand at the bottom of the book
limb(P['sh'],P['elR'],78,ARM)
# book: open hardback, 24 cm tall (head height 367 px), each cover 16 cm (245 px), turned counter clockwise
bc=(P['bcx'],P['bcy']); bw,bh=245,367
back=rot([(bc[0]-bw,bc[1]-bh/2),(bc[0],bc[1]-bh/2),(bc[0],bc[1]+bh/2),(bc[0]-bw,bc[1]+bh/2)],bc,P['bang'])
front=rot([(bc[0],bc[1]-bh/2),(bc[0]+bw,bc[1]-bh/2),(bc[0]+bw,bc[1]+bh/2),(bc[0],bc[1]+bh/2)],bc,P['bang'])
d.polygon(back,fill=BOOK2); d.polygon(front,fill=BOOK)
lab=rot([(bc[0]+35,bc[1]-bh/2+45),(bc[0]+bw-30,bc[1]-bh/2+45),(bc[0]+bw-30,bc[1]-bh/2+175),(bc[0]+35,bc[1]-bh/2+175)],bc,P['bang'])
d.polygon(lab,fill=LABEL)
limb(P['elR'],rot([(bc[0]-bw+40,bc[1]+bh/2-10)],bc,P['bang'])[0],70,ARM)
hr=rot([(bc[0]-bw+40,bc[1]+bh/2-10)],bc,P['bang'])[0]; d.ellipse((hr[0]-48,hr[1]-48,hr[0]+48,hr[1]+48),fill=(120,120,120))
d.ellipse((P['handL'][0]-50,P['handL'][1]-50,P['handL'][0]+50,P['handL'][1]+50),fill=(120,120,120))
wt=(P['elL'][0]*0.12+P['handL'][0]*0.88, P['elL'][1]*0.12+P['handL'][1]*0.88); d.ellipse((wt[0]-22,wt[1]-22,wt[0]+22,wt[1]+22),fill=DARK)
A2=np.asarray(im).copy(); A2[CT:]=A[CT:]; im=Image.fromarray(A2); d=ImageDraw.Draw(im)
im.save('layout.png')
# preview with sight line for Baz only
pv=im.copy(); dp=ImageDraw.Draw(pv)
eye=rot([(c[0]-80,c[1]+40)],c,P['hang'])[0]
jar=(735,850)
n=24
for i in range(0,n,2):
    a=i/n; b=(i+1)/n
    dp.line([(eye[0]+(jar[0]-eye[0])*a,eye[1]+(jar[1]-eye[1])*a),(eye[0]+(jar[0]-eye[0])*b,eye[1]+(jar[1]-eye[1])*b)],fill=(255,0,0),width=6)
pv.save('preview.png'); pv.resize((960,540)).save('/tmp/wire.png')
print('CT',CT)
