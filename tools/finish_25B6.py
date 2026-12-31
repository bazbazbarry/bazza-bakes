"""#25 B6: B4 (Baz's clock position) with B5's hand on its outside edge, joined at the wrist left of the watch (edges within 6 px);
Gemini's counter-top line cleared on bare counter. Nothing else from B5 is taken (it drifted elsewhere)."""
import numpy as np,cv2
from PIL import Image
B4=np.array(Image.open('library/approved-scenes/source/25 B4.jpg').convert('RGB')).astype(float)
N=np.array(Image.open('library/approved-scenes/source/25 B5 (hand on its edge).jpg').convert('RGB')).astype(float);H,W,_=B4.shape
y0,y1,x0,x1=1036,1234,1270,1572
m=np.zeros((H,W));m[y0:y1,x0:x1]=1;m=cv2.GaussianBlur(m,(0,0),2);m[y0+4:y1,x0+4:x1-4]=1
out=B4*(1-m[...,None])+N*m[...,None]
o=out.astype(int);r,g,b=o[...,0],o[...,1],o[...,2];grn=(g>180)&(r<120)&(b<120);mag=(r>190)&(b>190)&(g<110);CT=int(np.argmax(mag[:,5]))
GC=np.median(o[50:300,50:300].reshape(-1,3),0).astype(int);MC=np.median(o[1300:1420,50:300].reshape(-1,3),0).astype(int)
for x in range(W):
    if grn[CT-14,x] and mag[CT+8,x]: o[CT-9:CT,x]=GC;o[CT:CT+6,x]=MC
Image.fromarray(np.uint8(np.clip(o,0,255))).save('build/25/B6/Out cold on the counter.png')
Image.fromarray(np.uint8(np.clip(o,0,255))).crop((1200,980,1750,1240)).resize((825,390)).save('/tmp/b6.png')
