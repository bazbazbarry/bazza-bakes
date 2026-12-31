import numpy as np
from PIL import Image,ImageDraw
src='/mnt/user-data/uploads/6912d79f-image.jpg'
im=np.array(Image.open(src).convert('RGB')).astype(int);H,W,_=im.shape
S=0.87; jx0,jx1,jy0,jy1=786,1182,858,1240
# his hand stays exactly where it is (on the lid); the jar shrinks about its lid, so it now stands further back on the fridge floor
hand=[(968,812),(1060,790),(1180,800),(1300,840),(1300,1000),(1200,960),(1100,935),(1000,905),(968,880)]
m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon(hand,fill=255);HM=np.array(m)>0
out=im.copy()
jar=im[jy0:jy1,jx0:jx1].copy()
clean=jar.copy(); clean[:,0:10]=255; clean[:,387:]=255; clean[1170-jy0:1180-jy0,:40]=255; clean[1170-jy0:1180-jy0,360:]=255
dk=jar.sum(2)<450; osil=np.zeros(dk.shape,bool)
for r in range(dk.shape[0]):
    c=np.where(dk[r,12:-6])[0]
    if len(c)>1: osil[r,c.min()+12:c.max()+13]=True
from scipy import ndimage
osil=ndimage.binary_dilation(osil,iterations=3)&~HM[jy0:jy1,jx0:jx1]
sub=out[jy0:jy1,jx0:jx1]; sub[osil]=[255,255,255]
NV=[22,34,71]
for y in range(850,1176):
    for x in (791,792,793,1175,1176,1177):
        if not HM[y,x]: out[y,x]=NV
out[1174:1176,792:1178]=NV
# back-wall bottom line (y~1180) and the floor's front edge stay continuous
Image.fromarray(np.uint8(out)).save('/tmp/_o.png'); o=Image.open('/tmp/_o.png'); d=ImageDraw.Draw(o)
out=np.array(o).astype(int)
nw,nh=round(jar.shape[1]*S),round(jar.shape[0]*S)
J=np.array(Image.fromarray(np.uint8(clean)).resize((nw,nh),Image.LANCZOS)).astype(int)
cx=(jx0+jx1)//2; px=cx-nw//2+8; py=jy0+6
# opaque jar: fill its silhouette white, then its lines
dark=J.sum(2)<450; rows=[]
sil=np.zeros(dark.shape,bool)
for r in range(nh):
    c=np.where(dark[r])[0]
    if len(c)>1: sil[r,c.min():c.max()+1]=True
reg=out[py:py+nh,px:px+nw]; hm=HM[py:py+nh,px:px+nw]
put=sil&~hm
reg[put]=J[put]
Image.fromarray(np.uint8(np.clip(out,0,255))).save('/home/claude/posekit/build/03/fix4/1 Fridge jar paste-up.png')
Image.fromarray(np.uint8(out)).crop((700,760,1420,1260)).save('/tmp/jf.png')
print('jar height',jy1-jy0,'->',nh,'base at',py+nh)
