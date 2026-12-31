"""#03: put the approved master Kilner jar (prop sheet) back in at true size under his hand, over Gemini's tidied take.
Gemini's joins tidy redrew the jar tall and slim (not the master jar). Size: 0.66 x hm, as in the approved feed pose."""
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage
G=np.array(Image.open('/mnt/user-data/uploads/119f5bbe-image.jpg').convert('RGB')).astype(int);H,W,_=G.shape
L=G.sum(2)
# his hand + arm: the white region enclosed by its outline, seeded inside the hand, kept to the hand's box
box=np.zeros((H,W),bool);box[780:1010,960:1330]=True
white=(L>600)&box
lab,_=ndimage.label(white);seed=lab[880,1150];assert seed>0,'seed not in hand'
hand=ndimage.binary_dilation(lab==seed,iterations=7)
# Gemini's jar silhouette inside the fridge (between the back-wall lines), minus the hand
dk=(L<450);sil=np.zeros((H,W),bool)
for y in range(850,1240):
    xs=np.where(dk[y,800:1168])[0]
    if len(xs)>1: sil[y,800+xs.min():800+xs.max()+1]=True
sil=ndimage.binary_dilation(sil,iterations=3)&~hand;sil[:,:798]=False;sil[:,1171:]=False
out=G.copy();out[sil]=[255,255,255]
NV=np.array([22,34,71])
out[1174:1176,795:1175][~hand[1174:1176,795:1175]]=NV        # back wall's bottom edge
# the approved jar
hm=483;h=round(0.66*hm)
J=Image.open('library/props/Master Kilner jar.png').convert('RGBA');w=round(J.width*h/J.height);J=np.array(J.resize((w,h),Image.LANCZOS)).astype(float)
top=870;cx=985;px,py=cx-w//2,top
a=J[...,3:]/255;a=a*(~hand[py:py+h,px:px+w])[...,None]
reg=out[py:py+h,px:px+w].astype(float);out[py:py+h,px:px+w]=(reg*(1-a)+J[...,:3]*a).astype(int)
Image.fromarray(np.uint8(np.clip(out,0,255))).save('build/03/final/03 take 2 jar swap.png')
Image.fromarray(np.uint8(out)).crop((740,800,1300,1260)).save('/tmp/js.png')
print('jar',w,'x',h,'base at',py+h)
