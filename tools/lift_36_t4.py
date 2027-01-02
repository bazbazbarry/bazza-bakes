"""#36 take 4 paste-up, step 2 (Baz 2 Jan 09:45: 'a little too low to the counter... still low, but showing a bit more chest, so the
frame doesn't feel too empty'). He is lifted by L px behind the counter: everything of him above row YS (just under his watch) moves
up L; his last row above the counter (below his collar and watch) is carried straight down to fill the taller chest, so his
sides, apron straps and forearm simply run on down; his hand
gripping the counter edge stays where it is (the shirt behind it is carried down from just above it); the horn's free length turns
down about his holding hand so its fringe still ends just short of the jar's hat. Mock only: Gemini tidies."""
import sys, numpy as np
from PIL import Image
L=int(sys.argv[1]) if len(sys.argv)>1 else 160; ang=float(sys.argv[2]) if len(sys.argv)>2 else 15
src='library/pasteups/36 Take 4 paste-up (props).jpeg'
a=np.array(Image.open(src).convert('RGB')).astype(np.float32); H,W=a.shape[:2]
G=np.array([0,255,1],np.float32); CT=1250; X1=1500; YS=1240; BOT=CT-3
def isbg(z): return ((z[...,1]>170)&(z[...,0]<120)&(z[...,2]<120))|((z[...,0]>200)&(z[...,2]>200)&(z[...,1]<100))
hx0,hy0,hx1,hy1=370,1176,710,1300
fig=a[:BOT,:X1].copy()
hand=a[hy0:hy1,hx0:hx1].copy(); handm=~isbg(hand)
# take the hand out of him: the shirt behind it carried straight down from the row just above it
hm=handm[:BOT-hy0]; col=fig[hy0-2,hx0:hx1].copy(); col[:22]=255   # not his upper arm's edge at the box's left
for y in range(hy0,BOT):
    r=fig[y,hx0:hx1]; m=hm[y-hy0]; r[m]=col[m]
fgm=~isbg(fig)
out=a.copy(); out[:CT,:X1]=G
# top part up by L
top=fig[:YS]; tm=fgm[:YS]; dst=out[:YS-L,:X1]; dst[tm[L:]]=top[L:][tm[L:]]
# the new chest: his last row above the counter (below the collar and watch, so only his sides, apron straps and forearm cross it)
# carried straight down, so those lines simply run on down to the counter
last=fig[YS-1].copy(); lm=fgm[YS-1].copy()
# a long dark run on that row is a line lying across it (the apron's top edge), not a line running down: white there
dk=last.max(1)<150; x=0
while x<len(dk):
    if dk[x]:
        s0=x
        while x<len(dk) and dk[x]: x+=1
        if x-s0>14: last[max(0,s0-7):x+7]=255
    else: x+=1
for y in range(YS-L,BOT):
    r=out[y,:X1]; r[lm]=last[lm]
# the hand back on the counter edge
t=out[hy0:hy1,hx0:hx1]; t[handm]=hand[handm]
# the horn's free length turned down about his holding hand
PX,PY=1100,1040-L
hb=out[:CT,PX:X1].copy(); hmk=~isbg(hb); out[:CT,PX:X1][hmk]=G
canvas=Image.new('RGBA',(W,H),(0,0,0,0)); canvas.paste(Image.fromarray(np.dstack([hb,hmk*255]).astype(np.uint8),'RGBA'),(PX,0))
canvas=canvas.rotate(-ang,center=(PX,PY),resample=Image.BICUBIC)
r=np.array(canvas).astype(np.float32); al=r[...,3:]/255; out=out*(1-al)+r[...,:3]*al
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save('library/pasteups/36 Take 4 paste-up.jpeg',quality=95)
print('lifted',L,'horn turned',ang)
