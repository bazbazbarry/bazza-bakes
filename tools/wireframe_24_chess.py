import numpy as np, math
from PIL import Image, ImageDraw
src=np.asarray(Image.open('/home/claude/posekit/layouts/24 Chess against himself.png').convert('RGB')).astype(int)
H,W,_=src.shape; r,g,b=src[...,0],src[...,1],src[...,2]
grn=(g>200)&(r<90)&(b<90); mag=(r>200)&(g<90)&(b>200); CT=int(np.argmax(mag[:,W-5]))
grey=(abs(r-g)<10)&(abs(g-b)<10)&(r>110)&(r<215)
props=~grn&~mag&~grey
yy,xx=np.mgrid[0:H,0:W]
# drop the old figure, its knight and eye line, and the old captured pieces (re-drawn below to match the game)
props&=~((yy<800)&(xx<1300))                                   # anything up in his area: hand, knight, eye line
navywhite=((r<80)&(g<80)&(b<120))|((r>235)&(g>235)&(b>235))
props&=~(navywhite&(xx>=630)&(xx<870)&(yy<1000)&~((xx>860)))  # left captured pieces
props&=~(navywhite&(xx>=1270)&(xx<1400))                       # right captured pieces
props&=~((xx>=1140)&(xx<1210)&(yy<840))                         # the old knight in his hand
lx0,ly0,lx1,ly1=1160,836,1056,964                               # the old eye line from the knight down to the board
dist=np.abs((ly1-ly0)*xx-(lx1-lx0)*yy+lx1*ly0-ly1*lx0)/np.hypot(ly1-ly0,lx1-lx0)
props&=~((dist<10)&(yy>=825)&(yy<=970)&(xx>=1045)&(xx<=1170)&((r>200)&(g>200)&(b>200)))
props&=~((xx<640)&(yy<CT))                                       # stray edges of the old figure
A=np.zeros_like(src); A[:]=[0,255,0]; A[CT:]=[255,0,255]
im=Image.fromarray(A.astype(np.uint8)); d=ImageDraw.Draw(im)
BODY=(170,170,170); ARM=(140,140,140); HEAD=(150,150,150); FACE=(205,205,205); DARK=(70,70,70); HAND=(120,120,120)
NAVY=(31,41,74); WHITE=(250,250,248)
def limb(p,q,w,col=ARM):
    d.line([p,q],fill=col,width=w); r_=w//2
    for x,y in (p,q): d.ellipse((x-r_,y-r_,x+r_,y+r_),fill=col)
def rot(pts,c,ang):
    a=math.radians(ang); cx,cy=c
    return [(cx+(x-cx)*math.cos(a)+(y-cy)*math.sin(a), cy-(x-cx)*math.sin(a)+(y-cy)*math.cos(a)) for x,y in pts]
# torso: bent forward over the board from his hips behind the counter on the left, shoulders low and forward
d.polygon([(300,CT),(760,CT),(860,760),(820,660),(640,620),(470,650),(340,740)],fill=BODY)
# far arm (his left, watch): up behind his head, hand scratching the back of it
limb((520,650),(430,430),84); limb((430,430),(560,380),74); d.ellipse((520,330,620,430),fill=HAND); d.ellipse((440,385,485,430),fill=DARK)
# head: true size (367 px), lowered right over the board's near corner, turned to our right, tipped down to the knight
c=(760,520); hang=-14
oval=[(c[0]+145*math.cos(t),c[1]+183*math.sin(t)) for t in np.linspace(0,2*math.pi,80)]
d.polygon(rot(oval,c,hang),fill=HEAD)
face=[(c[0]+40+118*math.cos(t),c[1]+30+150*math.sin(t)) for t in np.linspace(0,2*math.pi,80)]
d.polygon(rot([(x,y) for x,y in face if y>c[1]-70]+[(c[0]+150,c[1]-70),(c[0]-80,c[1]-70)],c,hang),fill=FACE)
for gx in (-10,95):
    gl=rot([(c[0]+gx,c[1]+10),(c[0]+gx+80,c[1]+10),(c[0]+gx+80,c[1]+55),(c[0]+gx,c[1]+55)],c,hang); d.line(gl+[gl[0]],fill=DARK,width=7)
    e=rot([(c[0]+gx+58,c[1]+40)],c,hang)[0]; d.ellipse((e[0]-10,e[1]-10,e[0]+10,e[1]+10),fill=DARK)
d.line(rot([(c[0]+5,c[1]-40),(c[0]+75,c[1]-62)],c,hang),fill=DARK,width=12)      # one brow up
d.line(rot([(c[0]+105,c[1]-40),(c[0]+175,c[1]-34)],c,hang),fill=DARK,width=12)   # the other level
d.polygon(rot([(c[0]+30,c[1]+115),(c[0]+140,c[1]+115),(c[0]+130,c[1]+137),(c[0]+40,c[1]+137)],c,hang),fill=DARK)
# near arm (his right, no watch): reaching out over the board, the knight pinched by its head and just lifted off its square
limb((800,700),(960,800),86); limb((960,800),(1075,760),76)
d.ellipse((1060,720,1140,800),fill=HAND)
kn=[(1088,790),(1112,790),(1118,820),(1128,840),(1126,880),(1080,880),(1084,850),(1072,830)]
d.polygon(kn,fill=NAVY)
im=Image.fromarray(np.where(props[...,None],src,np.asarray(im)).astype(np.uint8)); d=ImageDraw.Draw(im)
# captured pieces, matching the game: a light bishop and a light knight on the left of the board, a dark knight on the right
def piece(x,base,h,col,knight=False):
    if knight: d.polygon([(x-22,base),(x+22,base),(x+18,base-h*0.5),(x+26,base-h*0.85),(x+4,base-h),(x-14,base-h*0.8),(x-18,base-h*0.45)],fill=col,outline=NAVY)
    else:
        d.rectangle((x-20,base-h*0.45,x+20,base),fill=col,outline=NAVY); d.ellipse((x-16,base-h,x+16,base-h*0.4),fill=col,outline=NAVY)
piece(680,975,110,WHITE); piece(745,985,95,WHITE,True); piece(1330,990,95,NAVY,True)
im.save('layout.png')
pv=im.copy(); dp=ImageDraw.Draw(pv); e=rot([(c[0]+98,c[1]+40)],c,hang)[0]; t=(1100,840)
for i in range(0,20,2):
    a0=i/20; a1=(i+1)/20; dp.line([(e[0]+(t[0]-e[0])*a0,e[1]+(t[1]-e[1])*a0),(e[0]+(t[0]-e[0])*a1,e[1]+(t[1]-e[1])*a1)],fill=(255,0,0),width=6)
pv.save('24 wireframe preview.png'); pv.resize((960,540)).save('/tmp/w24.png')
