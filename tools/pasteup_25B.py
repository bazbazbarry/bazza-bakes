"""#25 B (lying on the counter, Baz's Gemini take 22:47): his lower body at true adult size, running out of the frame on the right
(Baz 22:51). His head is about 490 px hair to chin here, so his waist sits 1.5 heads past his chin (x ~2025) and his hips and
thighs, about as deep as his chest lying down, carry on past the right edge. The small legs, the stool and the extra counter
lines go; a grey shape marks the true-size lower body for Gemini to draw."""
import numpy as np
from PIL import Image,ImageDraw
SRC='library/approved-scenes/source/25 B on the counter (Baz Gemini).jpg'
A=np.array(Image.open(SRC).convert('RGB')).astype(int);H,W,_=A.shape
r,g,b=A[...,0],A[...,1],A[...,2];mag=(r>190)&(b>190)&(g<110);CT=int(np.argmax(mag[:,5]))
GC=np.median(A[50:300,50:300].reshape(-1,3),0).astype(int);MC=np.median(A[1300:1420,50:300].reshape(-1,3),0).astype(int)
out=A.copy();X=np.arange(W)[None,:];Y=np.arange(H)[:,None]
out[(X>=2010)&(Y<CT)]=GC                    # his small hips, legs and shoe
out[CT+40:]=MC                           # the stool and the extra counter edges: one flat counter front
out[(X>=2010)&(Y>=CT-4)&(Y<CT+40)]=MC
im=Image.fromarray(np.uint8(out));d=ImageDraw.Draw(im)
body=[(1990,742),(2060,712),(2160,676),(2290,662),(2420,672),(2576,700),(2576,CT+2),(1990,CT+2)]
d.polygon(body,fill=(150,150,150))
im.save('build/25/B2/1 B paste-up.png');im.resize((1288,724)).save('/tmp/b2.png');print('CT',CT)
