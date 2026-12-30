import numpy as np, math
from PIL import Image, ImageDraw, ImageFont
W,H=1920,1080; CT=926; PX=16          # 16 px per cm: his head (23 cm) is 367 px, 0.34 of the frame
NAVY=(31,41,74); WHITE=(250,250,248); GREY=(170,170,170); ARM=(140,140,140); HEAD=(150,150,150); FACE=(205,205,205); DARK=(70,70,70)
bowl=Image.open('/home/claude/posekit/layouts/23 Flour bag curls.png').convert('RGB').crop((240,700,760,1000))
def base():
    im=Image.new('RGB',(W,H),(0,255,0)); d=ImageDraw.Draw(im); d.rectangle((0,CT,W,H),fill=(255,0,255)); return im,d
def limb(d,p,q,w,col=ARM):
    d.line([p,q],fill=col,width=w); r=w//2
    for x,y in (p,q): d.ellipse((x-r,y-r,x+r,y+r),fill=col)
def him(d,cx,top,lean=0):
    # head 367 tall, torso to the counter; turned to our left, leaning in by 'lean' px
    hx=cx-lean; d.polygon([(cx-240,CT),(cx+230,CT),(cx+250,top+560),(cx+170,top+470),(hx-140,top+460),(hx-230,top+540)],fill=GREY)
    d.ellipse((hx-145,top,hx+145,top+367),fill=HEAD); d.ellipse((hx-150,top+90,hx+80,top+360),fill=FACE)
    for gx in (-120,-20): d.rectangle((hx+gx,top+170,hx+gx+75,top+212),outline=DARK,width=7); d.ellipse((hx+gx+10,top+156,hx+gx+30,top+176),fill=DARK)
    d.rectangle((hx-120,top+262,hx-20,top+282),fill=DARK)
    return hx
def keys(d,x0,x1,y,depth,front=0):
    # white keys seen from slightly above (depth px), black keys on the far half; optional front face (front px)
    d.rectangle((x0,y,x1,y+depth),fill=WHITE,outline=NAVY,width=3)
    kw=2.3*PX
    x=x0
    i=0
    while x<x1:
        d.line([(x,y),(x,y+depth)],fill=NAVY,width=2)
        if i%7 not in (2,6) and x+kw*0.7<x1: d.rectangle((x+kw*0.65,y,x+kw*1.35,y+depth*0.55),fill=NAVY)
        x+=kw; i+=1
    if front: d.rectangle((x0,y+depth,x1,y+depth+front),fill=NAVY)
def sheet(d,x,y):
    d.polygon([(x,y),(x+170,y-30),(x+190,y+200),(x+20,y+230)],fill=WHITE,outline=NAVY)
    for k in range(5): d.line([(x+30,y+60+k*28),(x+170,y+30+k*28)],fill=(120,120,140),width=2)
def bowlpaste(im,x): im.paste(bowl,(x,CT-226))
panels=[]
# A: built into the counter, full width, keys set flush into the counter top
im,d=base(); bowlpaste(im,140); hx=him(d,1300,250,60)
d.rectangle((0,CT-6,W,CT+92),fill=NAVY); keys(d,0,W,CT-2,70)
limb(d,(1080,720),(1150,880),80); limb(d,(1450,700),(1420,880),80)
sheet(d,560,560); panels.append(('A  Built into the counter, edge to edge',im))
# B: his P45 on the counter at true size (132.6 cm = 2122 px), running off the frame to our right
im,d=base(); bowlpaste(im,60); hx=him(d,1150,230,50)
x0=640; d.rectangle((x0,CT-246,x0+2122,CT),fill=NAVY); keys(d,x0+60,x0+2122-60,CT-246+40,60)
limb(d,(930,700),(1000,690),80); limb(d,(1350,690),(1280,690),80)
sheet(d,380,520); panels.append(('B  His P45 on the counter, true size, cropped by the frame',im))
# C: his P45 turned at an angle on the counter, so its length runs back into the room and it fits the frame
im,d=base(); bowlpaste(im,60)
hx=him(d,1380,240,40)
P=[(700,CT-40),(1700,CT-220),(1745,CT-150),(745,CT+20)]
d.polygon(P,fill=NAVY); d.polygon([(720,CT-60),(1690,CT-232),(1710,CT-200),(740,CT-28)],fill=WHITE,outline=NAVY)
for t in np.linspace(0,1,40): x=720+t*970; y=CT-60-t*172; d.line([(x,y),(x+20,y+32)],fill=NAVY,width=2)
limb(d,(1200,700),(1150,760),80); limb(d,(1560,690),(1480,700),80)
sheet(d,430,560); panels.append(('C  His P45 angled on the counter, whole, running back into the room',im))
f=ImageFont.load_default()
out=Image.new('RGB',(1920,3*1080//2+3*60),'white'); y=0; d=ImageDraw.Draw(out)
for t,p in panels:
    d.text((20,y+18),t,fill=(0,0,0),font=ImageFont.load_default(size=34)); out.paste(p.resize((960,540)),(0,y+60)); y+=600
out=out.crop((0,0,960,y)); out.save('approaches.png'); print(out.size)
