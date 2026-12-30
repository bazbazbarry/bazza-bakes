import numpy as np
from PIL import Image, ImageDraw
im=Image.open('pasteD.jpg').convert('RGB'); A=np.asarray(im).copy(); Ai=A.astype(int)
navy=tuple(int(v) for v in np.median(Ai[Ai.sum(2)<150].reshape(-1,3),0))
g=(Ai[:,:,1]>180)&(Ai[:,:,0]<140)&(Ai[:,:,2]<140)
dark=Ai.sum(2)<250
def pm(poly):
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon(poly,fill=255); return np.asarray(m)>0
fillw=pm([(1448,598),(1490,628),(1525,645),(1540,705),(1765,705),(1765,520),(1600,538),(1500,560)])
A[fillw&g]=[255,255,255]
left=pm([(1395,600),(1446,596),(1490,628),(1520,645),(1534,705),(1395,705)])
# book top edge is navy/pages: only clear what is above the book (y < book top at that column)
A[left & ~dark & (np.mgrid[0:A.shape[0],0:A.shape[1]][0]<700)]=[0,255,0]
im2=Image.fromarray(A); d=ImageDraw.Draw(im2)
d.line([(1444,594),(1470,614),(1495,630),(1522,646)],fill=navy,width=9,joint='curve')
d.line([(1522,646),(1536,700)],fill=navy,width=9)
im2.save('pasteD2.jpg',quality=93)
c=im2.crop((1150,450,1800,800)); c.resize((1300,700)).save('/tmp/dz.png'); im2.resize((1288,724)).save('/tmp/pasteD.png')
