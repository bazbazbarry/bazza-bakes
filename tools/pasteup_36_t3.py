"""#36 take 4 paste-up (2 Jan, RULES 17): take 3 landed the size (head 0.31 of the frame) and the happy eyes, but Gemini drew the jar
and glass about 20% big against him (jar 0.73 of his head, true 0.61; glass 0.53, true 0.43) and put three age lines on his forehead.
The jar with its hat and the glass are shrunk to true size about their bases on the counter, in place; the forehead lines are lifted
out. Mock only: Gemini tidies."""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
a=np.array(Image.open('library/reference-photos/36/Take 3 (raw).jpg').convert('RGB')).astype(np.float32); H,W=a.shape[:2]
G=np.array([0,255,1],np.float32); M=np.array([255,1,255],np.float32); CT=1250
HEAD=445.0
def isbg(z): return ((z[...,1]>170)&(z[...,0]<120)&(z[...,2]<120))|((z[...,0]>200)&(z[...,2]>200)&(z[...,1]<100))
def shrink(box,s,base_y):
    x0,y0,x1,y1=box; blk=a[y0:y1,x0:x1].copy(); keep=~isbg(blk)&(np.abs(blk-G).sum(2)>90)&(np.abs(blk-M).sum(2)>90)
    # wipe the old object back to flat green above the counter, magenta below
    z=a[y0:y1,x0:x1]; rows=np.arange(y0,y1)[:,None].repeat(x1-x0,1)
    wipe=nd.binary_dilation(keep,iterations=4)          # the faint halo round the old outline too
    z[wipe&(rows<CT)]=G; z[wipe&(rows>=CT)]=M
    rgba=np.dstack([blk,keep*255]).astype(np.uint8); im=Image.fromarray(rgba,'RGBA')
    im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS); r=np.array(im).astype(np.float32)
    cx=(x0+x1)/2; ox=round(cx-r.shape[1]/2); oy=round(base_y-(base_y-y0)*s)
    al=r[...,3:]/255; t=a[oy:oy+r.shape[0],ox:ox+r.shape[1]]; t[:]=t*(1-al)+r[...,:3]*al
shrink((1500,800,1900,1290),(0.61*HEAD)/326,1284)
shrink((1900,1040,2152,1290),(0.43*HEAD)/237,1284)
# his forehead: the three long age lines between his brows and his hair, lifted out to white
fx0,fy0,fx1,fy1=700,770,990,830
z=a[fy0:fy1,fx0:fx1]; dk=z.max(2)<150; lab,n=nd.label(dk)
for i,s in enumerate(nd.find_objects(lab),1):
    w=s[1].stop-s[1].start; h=s[0].stop-s[0].start
    if w>40 and h<22 and s[0].start>0 and s[0].stop<z.shape[0]: z[nd.binary_dilation(lab==i,iterations=2)]=255
Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save('library/pasteups/36 Take 4 paste-up.jpeg',quality=95)
