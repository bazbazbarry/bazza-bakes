"""#31 the Flour Times (1 Jan, v2): a real FT Weekend broadsheet, folded in half and held open, so we see the back page (left)
and the front page (right), on FT salmon. Drawn at 50 px per cm (75 x 41 cm), finished art: it is laid onto the paper Gemini
draws in the scene, his hands kept on top. Fraunces (headlines, masthead) and Fira Sans (labels), as drawn."""
from PIL import Image,ImageDraw,ImageFont
import math
S=50;W,H=75*S,41*S
NV=(22,34,71);WH=(255,255,255);SAL=(248,216,196);PIC=(238,199,176);TXT=tuple(round(0.62*n+0.38*s) for n,s in zip(NV,SAL))
FR='tools/Fraunces-Bold.ttf';GF='/usr/share/fonts/truetype/google-fonts/ofl/firasans/'
def F(n): return ImageFont.truetype(FR,n)
def FS(n,w='SemiBold'): return ImageFont.truetype(GF+f'FiraSans-{w}.ttf',n)
im=Image.new('RGB',(W,H),SAL);d=ImageDraw.Draw(im)
def text(xy,s,f,fill=NV,anchor='la'): d.text(xy,s,font=f,fill=fill,anchor=anchor)
def tw(s,f): return d.textlength(s,font=f)
def body(x0,y0,x1,y1,step=22,h=6):
    y=y0;i=0
    while y+h<=y1:
        e=x1-((x1-x0)*0.3 if i%7==6 else 0);d.rectangle((x0,y,e,y+h),fill=TXT);y+=step;i+=1
    return y
def cols(x0,x1,n,g=30):
    w=(x1-x0-g*(n-1))/n;return [(round(x0+i*(w+g)),round(x0+i*(w+g)+w)) for i in range(n)]
def rule(x0,x1,y,w=3): d.line((x0,y,x1,y),fill=NV,width=w)
m=70;P=W//2
d.line((P,0,P,H),fill=tuple(round(0.8*s+0.2*n) for n,s in zip(NV,SAL)),width=6)        # the fold
# =============== FRONT PAGE (right) ===============
fx0,fx1=P+m,W-m;C=cols(fx0,fx1,6)
# skyline teasers: three illustrated puffs above the masthead
def loaf(cx,cy,r):
    d.chord((cx-r,cy-r*0.75,cx+r,cy+r*0.75),180,360,fill=WH,outline=NV,width=5);d.line((cx-r,cy,cx+r,cy),fill=NV,width=5)
    d.arc((cx-r*0.55,cy-r*0.62,cx+r*0.45,cy+r*0.1),200,320,fill=NV,width=5)
def pot(cx,cy,r):
    d.rounded_rectangle((cx-r,cy-r*0.45,cx+r,cy+r*0.55),radius=r*0.25,fill=WH,outline=NV,width=5)
    d.rounded_rectangle((cx-r*1.08,cy-r*0.62,cx+r*1.08,cy-r*0.42),radius=8,fill=WH,outline=NV,width=5)
    d.ellipse((cx-r*0.2,cy-r*0.86,cx+r*0.2,cy-r*0.62),fill=WH,outline=NV,width=5)
    for s in (-1,1): d.rounded_rectangle((cx+s*r*1.0-(0 if s>0 else r*0.3),cy-r*0.1,cx+s*r*1.0+(r*0.3 if s>0 else 0),cy+r*0.12),radius=8,fill=WH,outline=NV,width=5)
def spoon(cx,cy,r):
    d.line((cx-r*0.9,cy+r*0.7,cx+r*0.35,cy-r*0.25),fill=NV,width=14);d.line((cx-r*0.9,cy+r*0.7,cx+r*0.35,cy-r*0.25),fill=WH,width=6)
    d.ellipse((cx+r*0.15,cy-r*0.85,cx+r*0.95,cy-r*0.05),fill=WH,outline=NV,width=5)
sk=cols(fx0,fx1,3,40);teasers=[(loaf,'Crust issues','Why your ear won\u2019t rise'),(pot,'Lunch with the FT','A Dutch oven, at 250\u00b0C'),(spoon,'How to Shape It','The weekend\u2019s big fold')]
for (a,b),(fn,t1,t2) in zip(sk,teasers):
    d.rounded_rectangle((a,40,a+190,230),radius=95,fill=PIC);fn(a+95,142,64)
    text((a+215,78),t1,F(40));text((a+215,134),t2,FS(27,'Regular'))
rule(fx0,fx1,262,3)
# masthead
text(((fx0+fx1)/2,440),'FLOUR TIMES',F(205),anchor='ms')
rule(fx0,fx1,478,8);rule(fx0,fx1,494,2)
dl=FS(25);y=512
text((fx0,y),'SATURDAY 3 JANUARY 2027',dl);text(((fx0+fx1)/2,y),'WEEKEND  \u00b7  RISING EDITION',dl,anchor='ma');text((fx1,y),'\u00a31 OR ONE SCOOP OF FLOUR',dl,anchor='ra')
rule(fx0,fx1,556,2)
# World Starters box (the FT's World Markets), down the left column
a,b=C[0];top=586
d.rectangle((a,top,b,top+56),fill=NV);text(((a+b)/2,top+38),'WORLD STARTERS',FS(24,'Bold'),fill=WH,anchor='ms')
rows=[('Bubbles',True,'75%'),('Rye',True,'12%'),('Spelt',False,'3%'),('White',True,'8%'),('Wholemeal',True,'5%'),('Discard',False,'40%')]
y=top+100
for nm,up,pc in rows:
    text((a+8,y),nm,FS(24,'Regular'),anchor='ls');tx=b-98
    d.polygon([(tx,y-2),(tx+18,y-2),(tx+9,y-18)] if up else [(tx,y-18),(tx+18,y-18),(tx+9,y-2)],fill=NV)
    text((b-6,y),pc,FS(24,'SemiBold'),anchor='rs');rule(a,b,y+14,1);y+=52
body(a,y+30,b,H-300)
# the lead: one big headline across five columns and a standfirst
a=C[1][0];b=C[5][1]
hf=118
while tw('Dough up 75% overnight',F(hf))>b-a: hf-=2
text((a,690),'Dough up 75% overnight',F(hf),anchor='ls')
text((a,752),'Bakers race to shape as the night\u2019s rise beats every forecast',FS(38,'Regular'),anchor='ls')
# the picture: the bowl of risen dough
px0,py0,px1,py1=C[1][0],790,C[3][1],1400;d.rectangle((px0,py0,px1,py1),fill=PIC)
cx,cy=(px0+px1)/2,py0+400;R=250
d.ellipse((cx-R*1.2,py1-60,cx+R*1.2,py1-20),fill=tuple(round(0.85*p+0.15*n) for n,p in zip(NV,PIC)))          # its shadow on the table
d.chord((cx-R,cy-R*0.78,cx+R,cy+R*0.78),0,180,fill=WH,outline=NV,width=8)                                   # the bowl
d.rounded_rectangle((cx-R*0.34,cy+R*0.74,cx+R*0.34,cy+R*0.86),radius=10,fill=WH,outline=NV,width=7)       # its foot
dome=[(cx-R*1.02,cy+4)]+[(cx+R*1.1*math.cos(t),cy+R*0.06-R*0.7*math.sin(t)**1.15-R*0.04*math.sin(3*t)) for t in [math.pi-i*math.pi/60 for i in range(61)]]+[(cx+R*1.02,cy+4)]
d.polygon(dome,fill=WH);d.line(dome,fill=NV,width=8,joint='curve')                                          # the dough, domed right over the rim
d.line((cx-R*1.04,cy,cx+R*1.04,cy),fill=NV,width=9)                                                        # the rim
for (ox,oy,rr) in ((-0.55,-0.35,14),(-0.2,-0.58,10),(0.18,-0.42,16),(0.5,-0.25,11),(-0.05,-0.2,9),(0.35,-0.62,8),(-0.42,-0.12,8)):
    d.ellipse((cx+ox*R-rr,cy+oy*R-rr,cx+ox*R+rr,cy+oy*R+rr),outline=NV,width=4)
for s in (-1,1):                                                                                           # a little rise mark each side
    x=cx+s*R*1.18;d.line((x,cy-10,x,cy-R*0.62),fill=NV,width=5);d.polygon([(x-14,cy-R*0.62+6),(x+14,cy-R*0.62+6),(x,cy-R*0.62-18)],fill=NV)
text((px0,py1+40),'Last night\u2019s dough, pictured this morning. It has not been touched, officially',FS(24,'Italic'),anchor='ls')
# the chart: FT-style line chart
a,b=C[4][0],C[5][1];y0=790
text((a,y0+40),'Rising fast',F(46),anchor='ls');text((a,y0+84),'Dough volume, % rise since mixing',FS(26,'Regular'),anchor='ls')
gx0,gx1,gy0,gy1=a,b-70,y0+130,1330
for i,v in enumerate((0,25,50,75)):
    y=gy1-(gy1-gy0)*v/80;d.line((gx0,y,gx1,y),fill=NV if v==0 else tuple(round(0.7*s+0.3*n) for n,s in zip(NV,SAL)),width=4 if v==0 else 2)
    text((b,y+9),str(v),FS(26,'Regular'),anchor='rs')
for i,l in enumerate(('8pm','11pm','2am','5am','8am')): text((gx0+(gx1-gx0)*i/4,gy1+38),l,FS(24,'Regular'),anchor='ms')
pts=[(gx0+(gx1-gx0)*t,gy1-(gy1-gy0)*(75/80)*(1/(1+math.exp(-9*(t-0.55)))-0.007)/0.98) for t in [i/60 for i in range(61)]]
d.line(pts,fill=NV,width=9,joint='curve');ex,ey=pts[-1];d.ellipse((ex-14,ey-14,ex+14,ey+14),fill=NV)
text((ex-24,ey-30),'+75%',F(40),anchor='rs')
text((a,1400),'Source: the rubber band on the jar',FS(22,'Italic'),anchor='ls')
for (x0,x1) in C[1:6]: body(x0,1476,x1,H-300)
# basement: a light story across the foot
rule(C[1][0],fx1,H-270,3)
text((C[1][0],H-198),'Man, 35, insists he will not eat it all in one go',F(56),anchor='ls')
for (x0,x1) in cols(C[1][0],fx1,4): body(x0,H-160,x1,H-m)
body(C[0][0],H-270,C[0][1],H-m)
# =============== BACK PAGE (left) ===============
bx0,bx1=m,P-m;B=cols(bx0,bx1,6)
text((bx0,84),'24',F(40),anchor='ls');text(((bx0+bx1)/2,84),'FLOUR TIMES WEEKEND',FS(26,'SemiBold'),anchor='ms');text((bx1,84),'3 January 2027',FS(26,'Regular'),anchor='rs')
rule(bx0,bx1,108,3)
# the Lex column, here Levain (a levain is a sourdough starter)
a,b=B[0][0],B[1][1];d.rectangle((a,140,b,H-m),outline=NV,width=4);d.rectangle((a,140,b,250),fill=NV)
text((a+26,222),'LEVAIN',F(76),fill=WH,anchor='ls')
y=310
for lead,n in (('Crumb structure',9),('Proofing baskets',8),('Discard',7)):
    text((a+24,y),lead,FS(30,'Bold'),anchor='ls');y=body(a+24,y+26,b-24,y+26+22*n)+22
# its little chart, as Lex always has
cy0=y+20;text((a+24,cy0+20),'Proof times, hours',FS(24,'SemiBold'),anchor='ls')
bars=[(0.35,'Fri'),(0.55,'Sat'),(0.9,'Sun'),(0.5,'Mon')];bw=(b-a-48-3*26)/4
for i,(v,l) in enumerate(bars):
    x=a+24+i*(bw+26);d.rectangle((x,cy0+240-180*v,x+bw,cy0+240),fill=NV);text((x+bw/2,cy0+276),l,FS(22,'Regular'),anchor='ms')
rule(a+24,b-24,cy0+240,3);body(a+24,cy0+310,b-24,H-m-24)
# the story: Starter shares bubble, two lines set to the two columns, with its picture
a,b=B[2][0],B[3][1]
for k in range(80,40,-2):
    if tw('shares bubble',F(k))<=b-a: break
text((a,228),'Starter',F(k),anchor='ls');text((a,228+k*1.0),'shares bubble',F(k),anchor='ls')
ys=228+k*1.0+54
sf=30
while tw('Investors pile in as the jar doubles by lunch',FS(sf,'Regular'))>b-a: sf-=1
text((a,ys),'Investors pile in as the jar doubles by lunch',FS(sf,'Regular'),anchor='ls')
px0,py0,px1,py1=a,ys+34,b,ys+34+560;d.rectangle((px0,py0,px1,py1),fill=PIC)
jx,jy=(px0+px1)/2,py0+330;jw,jh=138,190
d.rounded_rectangle((jx-jw,jy-jh*0.75,jx+jw,jy+jh),radius=64,fill=WH,outline=NV,width=8)                # the clip-top jar
lv=jy-jh*0.2;d.rounded_rectangle((jx-jw+10,lv,jx+jw-10,jy+jh-10),radius=54,fill=(250,240,226))          # the starter, risen high
d.line((jx-jw+14,lv,jx+jw-14,lv),fill=NV,width=5)
d.line((jx-jw-8,jy+jh*0.5,jx+jw+8,jy+jh*0.5),fill=NV,width=12)                                          # the rubber band, where it started
d.rounded_rectangle((jx-jw*0.86,jy-jh*0.75-22,jx+jw*0.86,jy-jh*0.75+6),radius=8,fill=WH,outline=NV,width=7)   # the seal
d.chord((jx-jw*0.86,jy-jh*0.75-84,jx+jw*0.86,jy-jh*0.75+36),180,360,fill=WH,outline=NV,width=7)            # the glass lid
d.line((jx+jw*0.86,jy-jh*0.75-8,jx+jw*1.08,jy-jh*0.75+46),fill=NV,width=6);d.line((jx+jw*1.08,jy-jh*0.75+46,jx+jw*0.7,jy-jh*0.75+46),fill=NV,width=6)   # the wire clip
for (ox,oy,rr) in ((-0.5,0.55,16),(0.3,0.78,12),(-0.1,0.25,10),(0.55,0.1,14),(0.1,0.92,9),(-0.6,0.05,9),(0.2,-0.05,7)):
    d.ellipse((jx+ox*jw-rr,jy+oy*jh-rr,jx+ox*jw+rr,jy+oy*jh+rr),outline=NV,width=4)
for (ox,oy,rr) in ((-0.35,-1.35,12),(0.05,-1.55,16),(0.38,-1.4,9)):                                      # bubbles escaping over the lid
    d.ellipse((jx+ox*jw-rr,jy+oy*jh-rr,jx+ox*jw+rr,jy+oy*jh+rr),outline=NV,width=4)
text((a,py1+40),'Bubbles, pictured before the rally',FS(24,'Italic'),anchor='ls')
for (x0,x1) in cols(a,b,2): body(x0,py1+70,x1,H-m)
# markets table: Starters & valuations
a,b=B[4][0],B[5][1];d.rectangle((a,140,b,H-m),outline=NV,width=4)
text((a+20,206),'Starters & valuations',F(44),anchor='ls');rule(a,b,232,3)
names=[('Bubbles','+12%',0.8),('Clint Yeastwood','+8%',0.65),('Bread Pitt','+5%',0.55),('Doughy Parton','-3%',0.35),
       ('Yeast Side Story','+9%',0.7),('Sour Power','+15%',0.9),('Mother Hubbard','-6%',0.25),('Rye Society','+2%',0.45)]
gw=(b-a-60)/2;gh=(H-m-290-3*20)/4
for i,(nm,pc,lv) in enumerate(names):
    r,c=divmod(i,2);x=a+20+c*(gw+20);y=262+r*(gh+20)
    d.rectangle((x,y,x+gw,y+gh),fill=PIC)
    jx,jy=x+gw*0.25,y+gh*0.46;jw2,jh2=44,70
    d.rounded_rectangle((jx-jw2,jy-jh2*0.8,jx+jw2,jy+jh2),radius=18,fill=WH,outline=NV,width=5)
    d.rectangle((jx-jw2*0.9,jy-jh2*0.8-22,jx+jw2*0.9,jy-jh2*0.8+4),fill=WH,outline=NV,width=5)
    top=jy+jh2-(jh2*1.7)*lv;d.rounded_rectangle((jx-jw2+6,top,jx+jw2-6,jy+jh2-6),radius=12,fill=(250,238,220));d.line((jx-jw2+8,top,jx+jw2-8,top),fill=NV,width=4)
    for (ox,oy) in ((-0.4,0.6),(0.3,0.8),(0.0,0.4)):
        if jy+oy*jh2>top+8: d.ellipse((jx+ox*jw2-6,jy+oy*jh2-6,jx+ox*jw2+6,jy+oy*jh2+6),outline=NV,width=3)
    up=pc.startswith('+');num=pc[1:];nw=tw(num,F(38));tx=x+gw-14-nw-34
    d.polygon([(tx,jy-4),(tx+24,jy-4),(tx+12,jy-28)] if up else [(tx,jy-28),(tx+24,jy-28),(tx+12,jy-4)],fill=NV)
    text((x+gw-14,jy-2),num,F(38),anchor='rs')
    text((x+12,y+gh-18),nm,FS(24,'SemiBold'),anchor='ls')
im.save('review/Flour Times.png');print(im.size)
