"""#36 take 5 paste-up (Baz 2 Jan 10:15: the glass is smaller than on the float page and the jar smaller than on Feed; 'why are the
scales inconsistent?'). Take 4's props were sized to true centimetres against his head, but the live starter poses (feed, rise, day 1,
day 2, float) all draw the jar and glass bigger than that. The app's own props are the standard, so:
 - the jar and its hat are scaled by SJ about their base on the counter;
 - the glass is replaced by the live float pose's own glass (the same cut, library/props/Float glass (floating).png), at exactly its
   on-screen size in the float pose (live float art 795 px at 78.014% css: 3.277 px per css; this art 5.276 px per css).
Mock only: Gemini tidies."""
import sys, numpy as np
from PIL import Image
SJ=float(sys.argv[1]) if len(sys.argv)>1 else 1.2
src='library/approved-scenes/Party for the jar.jpeg'
a=np.array(Image.open(src).convert('RGB')).astype(np.float32); H,W=a.shape[:2]
G=np.array([0,255,1],np.float32); M=np.array([255,1,255],np.float32); CT=1252
def isbg(z): return ((z[...,1]>170)&(z[...,0]<120)&(z[...,2]<120))|((z[...,0]>200)&(z[...,2]>200)&(z[...,1]<100))
from scipy import ndimage as nd
def lift(box):
    x0,y0,x1,y1=box; blk=a[y0:y1,x0:x1].copy(); keep=~isbg(blk)&(np.abs(blk-G).sum(2)>90)&(np.abs(blk-M).sum(2)>90)
    z=a[y0:y1,x0:x1]; rows=np.arange(y0,y1)[:,None].repeat(x1-x0,1); wipe=nd.binary_dilation(keep,iterations=4)
    z[wipe&(rows<CT)]=G; z[wipe&(rows>=CT)]=M
    return blk,keep
def place(rgba,cx,base):
    r=np.array(rgba).astype(np.float32); ox=round(cx-r.shape[1]/2); oy=round(base-r.shape[0])
    al=r[...,3:]/255; t=a[oy:oy+r.shape[0],ox:ox+r.shape[1]]; t[:]=t*(1-al)+r[...,:3]*al
# the jar with its hat
jb=(1540,860,1870,1295); blk,keep=lift(jb)
ys,xs=np.where(keep); bx0,by0,bx1,by1=xs.min(),ys.min(),xs.max()+1,ys.max()+1
im=Image.fromarray(np.dstack([blk,keep*255]).astype(np.uint8)[by0:by1,bx0:bx1],'RGBA')
im=im.resize((round(im.width*SJ),round(im.height*SJ)),Image.LANCZOS)
jcx=jb[0]+(bx0+bx1)/2; base=jb[1]+by1
# the old glass out
gb=(1915,1030,2160,1295); gblk,gkeep=lift(gb); ys,xs=np.where(gkeep); gcx=gb[0]+(xs.min()+xs.max())/2
# the live float glass in, at its float-page size
gl=Image.open('library/props/Float glass (floating).png').convert('RGBA'); s=5.276/3.277
gl=gl.resize((round(gl.width*s),round(gl.height*s)),Image.LANCZOS)
shift=round((im.width-(bx1-bx0))/2)            # the bigger jar pushes the glass out a little to keep the gap
place(gl,gcx+shift+10,base); place(im,jcx,base)
Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save('library/pasteups/36 Take 5 paste-up.jpeg',quality=95)
print('jar x',SJ,'glass',gl.size,'jar',im.size)
