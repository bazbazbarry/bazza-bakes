import numpy as np, math
from PIL import Image, ImageDraw
src=np.asarray(Image.open('/home/claude/posekit/layouts/23 Piano break.png').convert('RGB')).copy()
mag=(src[:,:,0]>200)&(src[:,:,2]>200)&(src[:,:,1]<80); CT=int(np.where(mag[:,100])[0].min())
A=np.zeros_like(src); A[:]=[0,255,0]; A[CT:]=[255,0,255]
bowl_reg=src[700:CT+70,250:740].copy()                                 # the 24 cm bowl from the agreed layouts
im=Image.fromarray(A); d=ImageDraw.Draw(im)
NAVY=(31,41,74); WHITE=(250,250,248); PAPER=(238,234,222); BAG=(240,236,226); BAND=(222,214,200)
ARM=(140,140,140); HEAD=(150,150,150); FACE=(205,205,205); DARK=(70,70,70); HAND=(120,120,120); CAM=(225,222,210)
def limb(p,q,w,col=ARM):
    d.line([p,q],fill=col,width=w); r=w//2
    for x,y in (p,q): d.ellipse((x-r,y-r,x+r,y+r),fill=col)
# flour bag standing behind the backdrop, 22 cm tall (352 px), 13 cm wide (208 px)
d.rectangle((690,CT-352,898,CT),fill=BAG); d.rectangle((690,CT-352,898,CT-312),fill=BAND)
# paper sweep: an A3 sheet (29.7 cm wide = 475 px) lying flat under the bowl and curving up behind it, its top leaning on the bag
x0,x1=300,775
d.polygon([(x0+30,CT-330),(x1+25,CT-325),(x1,CT),(x0,CT)],fill=PAPER,outline=(150,150,140))
for k in range(3): d.arc((x0+5,CT-120+k*25,x1-5,CT+60+k*25),200,340,fill=(190,186,176),width=3)
A2=np.asarray(im).copy()
# the flat front of the sweep lies on the counter, inside the magenta strip
A2[CT:CT+55, x0-10:x1+10]=PAPER
# the bowl on its paper set
m=~((bowl_reg[:,:,1]>200)&(bowl_reg[:,:,0]<90)&(bowl_reg[:,:,2]<90))&~((bowl_reg[:,:,0]>200)&(bowl_reg[:,:,2]>200)&(bowl_reg[:,:,1]<80))
sub=A2[700:CT+70,250:740]; sub[m]=bowl_reg[m]
im=Image.fromarray(A2); d=ImageDraw.Draw(im)
# him crouched right down behind the counter, only head, forearms and hands above it, elbows propped on the counter
c=(1420,670)
limb((1600,915),(1370,660),74)                                                   # right forearm, behind his head, up to the camera's far end
d.ellipse((c[0]-145,c[1]-183,c[0]+145,c[1]+183),fill=HEAD); d.ellipse((c[0]-160,c[1]-100,c[0]+60,c[1]+178),fill=FACE)
d.rectangle((c[0]-25,c[1]-10,c[0]+50,c[1]+35),outline=DARK,width=7)            # far lens
d.line([(c[0]-20,c[1]+12),(c[0]+45,c[1]+12)],fill=DARK,width=9)                 # far eye squeezed shut
d.line([(c[0]-15,c[1]-50),(c[0]+55,c[1]-38)],fill=DARK,width=12)                # brow pulled down over the shut eye
d.line([(c[0]-140,c[1]-62),(c[0]-70,c[1]-75)],fill=DARK,width=12)               # near brow lifted
d.rectangle((c[0]-130,c[1]+110,c[0]-30,c[1]+130),fill=DARK)                     # moustache
d.ellipse((c[0]-105,c[1]+132,c[0]-80,c[1]+152),fill=(230,150,150))              # tongue tip out in concentration
# camera at his near eye, lens pointing at the bowl: 10.8 x 5.9 cm = 173 x 94 px
d.rounded_rectangle((1190,620,1363,714),radius=30,fill=CAM,outline=NAVY,width=4)
d.ellipse((1192,640,1240,688),outline=NAVY,width=5)
d.ellipse((1330,605,1400,675),fill=HAND)                                         # right hand on the far end, finger on the shutter
limb((1210,915),(1250,760),76)                                                   # left forearm up from the elbow on the counter
d.ellipse((1205,690,1310,770),fill=HAND)                                         # left hand (watch) cupping the camera from below
d.ellipse((1235,770,1280,815),fill=DARK)                                         # watch on his left wrist
# a 35 mm film canister, open, its lid beside it, on the counter by his right elbow
d.rectangle((1640,CT-80,1688,CT),fill=WHITE,outline=NAVY,width=4)
d.ellipse((1700,CT-14,1760,CT+4),fill=WHITE,outline=NAVY,width=4)
im.save('layout.png')
pv=im.copy(); dp=ImageDraw.Draw(pv); s=(1190,664); t=(540,830)
for i in range(0,20,2):
    a0=i/20; a1=(i+1)/20; dp.line([(s[0]+(t[0]-s[0])*a0,s[1]+(t[1]-s[1])*a0),(s[0]+(t[0]-s[0])*a1,s[1]+(t[1]-s[1])*a1)],fill=(255,0,0),width=6)
pv.save('23 rise portrait wireframe preview.png'); pv.resize((960,540)).save('/tmp/wc.png')
