"""#25 B (lying on the counter), Baz 22:56: B2 as the base; his hand from A2 (Baz's approved-looking hand, the same place);
A2's gently turned clock, a little further left; Gemini's counter-top line cleared on bare counter."""
import numpy as np, cv2
from PIL import Image
from scipy import ndimage
B=np.array(Image.open('library/approved-scenes/source/25 B2.jpg').convert('RGB')).astype(int)
A=np.array(Image.open('library/approved-scenes/source/25 A2.jpg').convert('RGB')).astype(int);H,W,_=B.shape
def keys(X):
    r,g,b=X[...,0],X[...,1],X[...,2];return (g>180)&(r<120)&(b<120),(r>190)&(b>190)&(g<110)
grnB,magB=keys(B);grnA,magA=keys(A);CT=int(np.argmax(magB[:,5]))
GC=np.median(B[50:300,50:300].reshape(-1,3),0).astype(int);MC=np.median(B[1300:1420,50:300].reshape(-1,3),0).astype(int)
out=B.copy()
# 1 the hand: A2's rectangle from the pillow edge to just past the watch, feathered at its top and right edges
y0,y1,x0,x1=1046,1232,1290,1574   # the wrist edges match within 4 px here, just left of the watch (B keeps its own watch)
m=np.zeros((H,W));m[y0:y1,x0:x1]=1;m=cv2.GaussianBlur(m,(0,0),2)
m[y0+4:y1,x0:x1-4]=1
out=(out*(1-m[...,None])+A*m[...,None]).astype(int)
# 2 the clock: clear B's, put A2's (turned a little) 45 px further left
def obj(X,grn,mag,bx):
    x0,y0,x1,y1=bx;s=~(grn|mag)[y0:y1,x0:x1];return s
bxB=(395,995,575,1195);sB=obj(B,grnB,magB,bxB)
hole=np.zeros((H,W),bool);hole[bxB[1]:bxB[3],bxB[0]:bxB[2]]=ndimage.binary_dilation(sB,iterations=4)
Y=np.arange(H)[:,None];out[hole&(Y<CT)]=GC;out[hole&(Y>=CT)]=MC
bxA=(380,995,585,1200);sA=obj(A,grnA,magA,bxA);ys,xs=np.where(sA)
out[bxA[1]+ys,bxA[0]+xs-45]=A[bxA[1]+ys,bxA[0]+xs]
# 3 the counter-top line on bare counter
g2,m2=keys(out)
for x in range(W):
    if g2[CT-14,x] and m2[CT+8,x]:
        out[CT-9:CT,x]=GC;out[CT:CT+6,x]=MC
Image.fromarray(np.uint8(np.clip(out,0,255))).save('build/25/B3/Out cold on the counter.png')
Image.fromarray(np.uint8(np.clip(out,0,255))).crop((250,950,1750,1250)).save('/tmp/b3.png');print('CT',CT)
