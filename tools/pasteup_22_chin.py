import numpy as np
from PIL import Image, ImageDraw
im=Image.open('pasteD.jpg').convert('RGB'); A=np.asarray(im).copy(); Ai=A.astype(int)
navy=tuple(int(v) for v in np.median(Ai[Ai.sum(2)<150].reshape(-1,3),0))
g=(Ai[:,:,1]>150)&(Ai[:,:,0]<170)&(Ai[:,:,2]<170); dark=Ai.sum(2)<250
def pm(poly):
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon(poly,fill=255); return np.asarray(m)>0
left=pm([(1370,636),(1428,634),(1478,658),(1518,668),(1534,714),(1370,780)])
A[left&~dark]=[0,255,0]
fillw=pm([(1428,634),(1478,658),(1518,668),(1534,714),(1668,626),(1762,778),(1775,555),(1590,572)])
A[fillw&g]=[255,255,255]
im2=Image.fromarray(A); d=ImageDraw.Draw(im2)
d.line([(1426,632),(1455,650),(1485,662),(1518,668)],fill=navy,width=9,joint='curve')
d.line([(1518,668),(1532,712)],fill=navy,width=9)
im2.save('pasteD2.jpg',quality=93)
im2.crop((1150,500,1850,850)).resize((1400,700)).save('/tmp/dz.png'); im2.resize((1288,724)).save('/tmp/pasteD.png')
