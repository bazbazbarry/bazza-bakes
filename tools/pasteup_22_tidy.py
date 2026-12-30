import numpy as np
from PIL import Image, ImageDraw
im=Image.open('pasteD2.jpg').convert('RGB'); A=np.asarray(im).copy(); Ai=A.astype(int)
g=(Ai[:,:,1]>150)&(Ai[:,:,0]<170)&(Ai[:,:,2]<170); navyish=Ai.sum(2)<250
def pm(poly):
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon(poly,fill=255); return np.asarray(m)>0
# wrist hole under the watch: fill white
A[pm([(1765,600),(1870,600),(1870,670),(1765,670)])&g]=[255,255,255]
# Baz: rub out the stray bit of right arm below the left of the book (keep book and hand)
book=navyish&pm([(1140,640),(1720,640),(1800,900),(1500,1060),(1240,1000)])
stub=pm([(1195,930),(1455,960),(1460,1240),(1195,1240)])
A[stub&~book]=[0,255,0]
im2=Image.fromarray(A); im2.save('pasteE.jpg',quality=93)
im2.resize((1288,724)).save('/tmp/pasteE.png'); im2.crop((1350,380,1700,560)).resize((700,360)).save('/tmp/eyes.png')
