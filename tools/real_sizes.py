# Real-size sheet for the final props (14 px = 1 cm, his head hair-to-chin 23 cm)
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy import ndimage as ndi
L='library/props/'; PX=14
def items(n):
    a=np.asarray(Image.open(L+f'Final props {n}.jpg').convert('RGB')).astype(int)
    r,g,b=a[...,0],a[...,1],a[...,2]; green=(g>150)&(g-r>60)&(g-b>60); mag=(r>110)&(b>110)&(g<205)&((r-g)>25)
    m=~green&~mag; m=ndi.binary_opening(m,iterations=2)
    lab,k=ndi.label(ndi.binary_dilation(m,iterations=25)); sz=ndi.sum(m,lab,range(1,k+1))
    bx=[(s,j+1) for j,(s,z) in enumerate(zip(ndi.find_objects(lab),sz)) if z>1500]
    bx=sorted(bx,key=lambda t:(round(t[0][0].stop/300),t[0][1].start))
    out=[]
    for s,j in bx:
        keep=(lab[s]==j)&m[s]; keep=ndi.binary_fill_holes(ndi.binary_dilation(keep,iterations=2))
        rgb=a[s].copy(); rgb[~keep]=255; gs=green[s]; rgb[gs]=255
        ys,xs=np.where(keep); out.append(Image.fromarray(rgb.astype('uint8')).crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)))
    return out
S={n:items(n) for n in ['1 Kitchen tools','2 Kitchen kit','3 Chess','4 Rest moments','5 Rest moments','6 Hero loaf']}
jar=Image.open(L+'Master Kilner jar.png').convert('RGBA'); jb=Image.new('RGBA',jar.size,'white'); jb.alpha_composite(jar); jar=jb.convert('RGB'); jar=jar.crop(Image.eval(jar.convert('L'),lambda v:255-v).getbbox())
P=[('Kitchen spray',S['1 Kitchen tools'][0],25,'h','sheet'),('Wood board',S['1 Kitchen tools'][2],40,'w','sheet'),('LAMPLIG board',S['1 Kitchen tools'][4],46,'w','IKEA'),('Bread knife',S['1 Kitchen tools'][6],33,'h','sheet'),('Wooden spoon',S['1 Kitchen tools'][9],30,'w','est'),
   ('Flour bag 1.5 kg',S['2 Kitchen kit'][0],22,'h','sheet'),('UFO lame',S['2 Kitchen kit'][1],8,'w','est'),('Clock',S['2 Kitchen kit'][3],7,'w','est'),('Mini fridge',S['2 Kitchen kit'][5],26,'h','est'),('Tea towel, folded',S['2 Kitchen kit'][7],22,'w','est'),('Kilner jar',jar,14,'h','est'),
   ('Hero loaf on rack',S['6 Hero loaf'][0],40,'w','sheet'),('Chess board',S['3 Chess'][1],42,'w','30 cm square'),('Phone and case',S['5 Rest moments'][1],22,'w','sheet'),('Plant',S['5 Rest moments'][2],30,'h','est'),('Mirror ball',S['5 Rest moments'][3],20,'w','est'),('Plant mister',S['5 Rest moments'][4],20,'h','sheet'),
   ('Pillows',S['4 Rest moments'][0],75,'w','UK standard'),('Waffle throw, folded',S['4 Rest moments'][2],40,'w','est'),('A3 pad',S['4 Rest moments'][3],42,'h','A3'),('Open book',S['4 Rest moments'][5],24,'h','sheet')]
head=Image.open('library/character/1 Character head front.png').convert('RGB'); s=23*PX/460
head=head.resize((int(head.width*s),int(head.height*s)),Image.LANCZOS); chin=int(495*s)
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',24); FS=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Regular.otf',20); FH=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',44)
W=3000; rows=[]; cur=[]; x=40+head.width+60
for p in P:
    im=p[1]; sc=p[2]*PX/(im.height if p[3]=='h' else im.width); w=max(int(im.width*sc),230)+50
    if x+w>W-40: rows.append(cur); cur=[]; x=40+head.width+60
    cur.append(p); x+=w
rows.append(cur)
RH=[max(max(int(p[1].height*p[2]*PX/(p[1].height if p[3]=='h' else p[1].width)) for p in r),chin)+150 for r in rows]
sheet=Image.new('RGB',(W,140+sum(RH)+40),'white'); d=ImageDraw.Draw(sheet)
d.text((40,40),'Final props at real size next to Bazza: 14 px = 1 cm, his head (hair to chin) 23 cm.  "est" = my estimate, please check.',font=FH,fill=(25,33,64))
y=140
for r,h in zip(rows,RH):
    base=y+h-100; x=40
    sheet.paste(head.crop((0,0,head.width,chin)),(x,base-chin)); d.text((x,base+14),'His head, 23 cm',font=F,fill=(25,33,64)); x+=head.width+60
    for lab,im,cm,ax,src in r:
        sc=cm*PX/(im.height if ax=='h' else im.width); im2=im.resize((max(1,int(im.width*sc)),max(1,int(im.height*sc))),Image.LANCZOS)
        sheet.paste(im2,(x,base-im2.height)); d.text((x,base+14),lab,font=F,fill=(25,33,64)); d.text((x,base+44),f'{cm} cm {"tall" if ax=="h" else "wide"} ({src})',font=FS,fill=(120,120,130))
        x+=max(im2.width,230)+50
    d.line((30,base,W-30,base),fill=(190,190,190),width=2); y+=h
sheet.save('scale/Real sizes final props.png')
sm=sheet.copy(); sm.thumbnail((2000,2400)); sm.save('/tmp/realsizes.jpg')
