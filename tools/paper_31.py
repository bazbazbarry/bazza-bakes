"""#31 the Flour Times, redesigned 1 Jan against a real FT Weekend: a salmon broadsheet on a six-column grid, folded in half and
held open, so we see the back page (left) and the front page (right). Front: skyline teasers above the masthead (the weekend edition
has no briefing panel), masthead band, dateline, a World Markets box (here World Starters), the lead with a big picture and a
front-page chart, a light 'basement' story at the foot. Back page: the Lex column (here Levain) and a markets table (Starters and
valuations, the jar grid). Drawn as the scene's navy line art with bars for words: Gemini copies the structure, Claude sets the
few words that read at phone size afterwards. Sizes in px at 25 px per cm: 75 x 41 cm."""
from PIL import Image,ImageDraw
import math
NV=(22,34,71);WH=(255,255,255);CM=25
W,H=75*CM,41*CM;im=Image.new('RGB',(W,H),WH);d=ImageDraw.Draw(im)
LW=4
def rect(b,w=LW,fill=None): d.rectangle(b,outline=NV,width=w,fill=fill)
def bar(x,y,w,h=10): d.rounded_rectangle((x,y,x+w,y+h),radius=h//2,fill=NV)
def lines(x0,y0,x1,y1,step=16,h=3,ragged=True):
    y=y0;i=0
    while y+h<=y1:
        e=x1-(0 if not ragged or i%5 else (x1-x0)*0.35);d.rectangle((x0,y,e,y+h),fill=NV);y+=step;i+=1
def cols(x0,x1,n,g=16):
    w=(x1-x0-g*(n-1))/n;return [(x0+i*(w+g),x0+i*(w+g)+w) for i in range(n)]
rect((0,0,W-1,H-1),w=6);P=W//2;d.line((P,0,P,H),fill=NV,width=4)   # the fold down the middle
m=34
# ---------- front page (right) ----------
fx0,fx1=P+m,W-m;C=cols(fx0,fx1,6)
# skyline teasers: three picture boxes with two bars each
sk=cols(fx0,fx1,3,22)
for (a,b) in sk:
    rect((a,22,a+86,108),w=3);bar(a+100,34,b-a-110,12);bar(a+100,60,(b-a-110)*0.7,9);bar(a+100,80,(b-a-110)*0.5,9)
d.line((fx0,124,fx1,124),fill=NV,width=3)
# masthead band: left blank for the wordmark, set after
d.rectangle((fx0,136,fx1,236),outline=NV,width=0);d.line((fx0,250,fx1,250),fill=NV,width=6);d.line((fx0,258,fx1,258),fill=NV,width=2)
for x,w in ((fx0,160),(fx0+(fx1-fx0)/2-90,180),(fx1-150,150)): bar(x,268,w,8)
d.line((fx0,286,fx1,286),fill=NV,width=2)
# left column: World Starters box, a small table with arrows
a,b=C[0];rect((a,300,b,560),w=3);bar(a+10,312,b-a-40,12);d.line((a,336,b,336),fill=NV,width=2)
for i in range(6):
    y=350+i*34;bar(a+10,y,(b-a)*0.42,8);tx=b-34;up=i%3!=1
    d.polygon([(tx,y+14),(tx+16,y+14),(tx+8,y-2)] if up else [(tx,y-2),(tx+16,y-2),(tx+8,y+14)],fill=NV);bar(b-90,y,44,8)
lines(a,580,b,H-130)
# the lead: headline across five columns, a big picture of risen dough and a front-page chart
a=C[1][0];b=C[5][1]
bar(a,302,b-a-40,26);bar(a,342,(b-a)*0.62,26)
pic=(a,392,C[3][1],700);rect(pic,w=3)
cx,cy=(pic[0]+pic[2])/2,(pic[1]+pic[3])/2+40;R=120
d.chord((cx-R*1.15,cy-R*0.8,cx+R*1.15,cy+R*0.8),0,180,fill=WH,outline=NV,width=5)             # the bowl
d.rectangle((cx-R*0.35,cy+R*0.8-2,cx+R*0.35,cy+R*0.8+12),outline=NV,width=4,fill=WH)         # its foot
d.pieslice((cx-R*1.0,cy-R*0.6,cx+R*1.0,cy+R*0.6),180,360,fill=WH,outline=NV,width=5)   # dough domed up over the rim
d.line((cx-R*1.15-6,cy,cx+R*1.15+6,cy),fill=NV,width=6)
for k in range(5):
    ox=cx-R*0.6+k*R*0.3;d.ellipse((ox-5,cy-30-((k*23)%30),ox+5,cy-20-((k*23)%30)),outline=NV,width=3)
ch=(C[4][0],392,b,700);rect(ch,w=3);bar(ch[0]+10,404,(ch[2]-ch[0])*0.6,9)
gx0,gy0,gx1,gy1=ch[0]+22,440,ch[2]-18,676;d.line((gx0,gy1,gx1,gy1),fill=NV,width=3);d.line((gx0,gy0,gx0,gy1),fill=NV,width=3)
pts=[(gx0+(gx1-gx0)*t,gy1-(gy1-gy0)*(0.08+0.82*(t**1.7))) for t in [i/12 for i in range(13)]];d.line(pts,fill=NV,width=5,joint='curve')
for (x0,x1) in C[1:6]: lines(x0,716,x1,H-150)
# basement: a light story across the foot of the page
d.line((C[1][0],H-138,fx1,H-138),fill=NV,width=3);bar(C[1][0],H-124,(fx1-C[1][0])*0.55,16)
for (x0,x1) in cols(C[1][0],fx1,4): lines(x0,H-96,x1,H-m)
lines(C[0][0],H-118,C[0][1],H-m)
# ---------- back page (left) ----------
bx0,bx1=m,P-m;B=cols(bx0,bx1,6)
d.line((bx0,40,bx1,40),fill=NV,width=3);bar(bx0,52,160,9);bar(bx1-140,52,140,9);d.line((bx0,74,bx1,74),fill=NV,width=2)
# the Lex column, here Levain: two columns in a ruled box, a column head to set after
a,b=B[0][0],B[1][1];rect((a,92,b,H-m),w=3);d.rectangle((a,92,b,150),fill=NV)
bar(a+14,172,(b-a)*0.8,16);bar(a+14,198,(b-a)*0.5,16)
for (x0,x1) in cols(a+14,b-14,2,14): lines(x0,236,x1,H-m-14)
# a news story beside it
a,b=B[2][0],B[3][1];bar(a,96,b-a,20);bar(a,126,(b-a)*0.6,20)
rect((a,164,b,380),w=3)                                                  # picture: the jar
jx,jy=(a+b)/2,272;d.rounded_rectangle((jx-44,jy-78,jx+44,jy+86),radius=16,outline=NV,width=5,fill=WH);d.rectangle((jx-48,jy-96,jx+48,jy-74),outline=NV,width=5,fill=WH)
for (ox,oy) in ((-16,20),(14,40),(-4,60),(18,6)): d.ellipse((jx+ox-8,jy+oy-8,jx+ox+8,jy+oy+8),outline=NV,width=3)
for (x0,x1) in cols(a,b,2): lines(x0,400,x1,H-m)
# markets table: Starters and valuations, the jar grid
a,b=B[4][0],B[5][1];rect((a,92,b,H-m),w=3);bar(a+12,106,(b-a)*0.7,12);d.line((a,132,b,132),fill=NV,width=2)
gw=(b-a-36)/2
for r in range(4):
    for c in range(2):
        x=a+12+c*(gw+12);y=148+r*150;rect((x,y,x+gw,y+132),w=2)
        jx=x+gw/2;jy=y+62;lv=[0.3,0.8,0.55,0.95,0.2,0.65,0.45,0.85][r*2+c]
        d.rounded_rectangle((jx-20,jy-34,jx+20,jy+38),radius=8,outline=NV,width=3,fill=WH)
        d.rectangle((jx-17,jy+36-66*lv,jx+17,jy+35),fill=(255,255,255),outline=None);d.line((jx-17,jy+36-66*lv,jx+17,jy+36-66*lv),fill=NV,width=2)
        bar(x+10,y+112,gw*0.5,7)
    lines(a+12,H-m-60,b-12,H-m-10,step=14)
im.save('build/31/paper/Flour Times reference.png')
# preview of the words Claude sets afterwards (only those that read at phone size)
from PIL import ImageFont
F=lambda n:ImageFont.truetype('tools/Fraunces-Bold.ttf',n)
t=im.copy();q=ImageDraw.Draw(t)
def centre(txt,f,cx,y,fill=NV):
    w=q.textlength(txt,font=f);q.text((cx-w/2,y),txt,font=f,fill=fill)
centre('FLOUR TIMES',F(92),(fx0+fx1)/2,132)
q.rectangle((C[1][0],300,C[5][1],372),fill=WH);q.text((C[1][0],296),'Dough up 75% overnight',font=F(46),fill=NV)
q.rectangle((C[0][0]+6,306,C[0][1]-6,330),fill=WH);q.text((C[0][0]+10,309),'WORLD STARTERS',font=F(12),fill=NV)
q.text((B[0][0]+16,100),'LEVAIN',font=F(40),fill=WH)
q.rectangle((B[4][0]+6,102,B[5][1]-6,128),fill=WH);q.text((B[4][0]+12,104),'Starters & valuations',font=F(16),fill=NV)
q.rectangle((B[2][0],94,B[3][1],150),fill=WH);q.text((B[2][0],92),'Starter shares bubble',font=F(23),fill=NV)
t.save('build/31/paper/Flour Times with type.png');im.resize((W//2,H//2)).save('/tmp/ftr.png');print(im.size)
