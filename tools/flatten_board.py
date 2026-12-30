import sys
from PIL import Image
import numpy as np
from scipy import ndimage as nd
src,dst=sys.argv[1],sys.argv[2]
im=Image.open(src).convert('RGB'); a=np.array(im).astype(int); H,W,_=a.shape
r,g,b=a[...,0],a[...,1],a[...,2]
mag=(r>200)&(g<80)&(b>200); grn=(g>200)&(r<80)&(b<80)
G=np.median(a[grn],0).astype(int); M=np.median(a[mag],0).astype(int)
ct=int(np.argmax(mag[:,W-40]))
obj=((r>190)&(g>190)&(b>190))|((r+g+b)<330)
openedge=grn[ct-8]&mag[ct+8]
obj[ct-7:ct+8,:]&=~openedge[None,:]
Y0=ct-70; XR=int(W*0.47)
lab,n=nd.label(nd.binary_closing(obj[Y0:, :XR],iterations=2))
big=np.argmax(nd.sum(np.ones_like(lab),lab,range(1,n+1)))+1
bm_=np.zeros_like(obj); bm_[Y0:, :XR]=nd.binary_fill_holes(lab==big); bm_=nd.binary_dilation(bm_,iterations=2)
ys,xs=np.where(bm_); t,bm,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
print('board',t,bm,x0,x1,'ct',ct)
crop=im.crop((x0,t,x1,bm)); cm=bm_[t:bm,x0:x1]
nt=ct+8; nh=bm-nt
sq=np.array(crop.resize((x1-x0,nh),Image.LANCZOS)).astype(float)
al=np.array(Image.fromarray((cm*255).astype(np.uint8)).resize((x1-x0,nh),Image.LANCZOS)).astype(float)[...,None]/255
out=a.copy(); rows=np.arange(H)[:,None]
out[bm_&(rows<ct)]=G; out[bm_&(rows>=ct)]=M
sqg=(sq[...,1]>150)&(sq[...,0]<150); sq[sqg]=M
reg=out[nt:bm,x0:x1].astype(float); out[nt:bm,x0:x1]=(reg*(1-al)+sq*al).astype(int)
res=Image.fromarray(np.clip(out,0,255).astype(np.uint8)); res.save(dst,quality=95)
n2=np.array(res).astype(int)
print('green px below counter',int(((n2[ct+2:,:,1]>150)&(n2[ct+2:,:,0]<150)).sum()),
      'changed px above ct-70',int((np.abs(n2[:ct-70]-a[:ct-70]).sum(2)>30).sum()))
s=res.copy(); s.thumbnail((1344,756)); s.save('/tmp/v2.jpg'); s.crop((0,560,700,756)).resize((1400,392)).save('/tmp/v2crop.jpg')
