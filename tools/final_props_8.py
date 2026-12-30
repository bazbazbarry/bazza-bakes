"""Final props 8: dough round (from sheet take 1, Baz OK) + his Lazymi scraper (scraper sheet take 2), one sheet at true scale.
Scraper scaled so 15.2 cm matches the dough's 20 cm; its outline thickened back to the sheet's line weight after scaling."""
import sys, os, importlib.util, numpy as np
from PIL import Image, ImageFilter
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.argv=['x']; spec=importlib.util.spec_from_file_location('bp',os.path.join(KIT,'tools/build_prompt.py')); bp=importlib.util.module_from_spec(spec)
try: spec.loader.exec_module(bp)
except SystemExit: pass
def boxes(path):
    dst=os.path.join(KIT,'library/props/__tmp.jpg'); Image.open(path).convert('RGB').save(dst,quality=95)
    b=bp.items('__tmp'); os.remove(dst); return b
P=lambda p: os.path.join(KIT,p)
dpath=P('library/props/parts/Final props 8 take 1 (dough kept).jpg'); spath=P('library/props/parts/Scraper take 2.jpg')
D=Image.open(dpath).convert('RGB'); bd=boxes(dpath); S=Image.open(spath).convert('RGB'); bs=boxes(spath)
pxcm=(bd[0][2]-bd[0][0])/20.0; k=15.2*pxcm/(bs[0][3]-bs[0][1]); pad=20
def isnavy(a): return (a[...,0]<110)&(a[...,1]<110)&(a[...,2]<160)
def thicken(c):
    A=np.asarray(c).copy(); a=A.astype(int); n=isnavy(a)
    M=np.asarray(Image.fromarray((n*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)))>128
    navy=np.median(a[n].reshape(-1,3),0).astype(np.uint8); A[M]=navy; return Image.fromarray(A)
crops=[D.crop((b[0]-pad,b[1]-pad,b[2]+pad,b[3]+pad)) for b in bd[:2]]
crops+=[thicken(S.crop((b[0]-pad,b[1]-pad,b[2]+pad,b[3]+pad)).resize((int((b[2]-b[0]+2*pad)*k),int((b[3]-b[1]+2*pad)*k)),Image.LANCZOS)) for b in bs[:2]]
W,H=2576,1449; out=Image.new('RGB',(W,H),(0,255,0)); gap=110
x=(W-(sum(c.width for c in crops)+gap*(len(crops)-1)))//2; base=880
for c in crops: out.paste(c,(x,base-c.height)); x+=c.width+gap
out.save(P('library/props/Final props 8 Dough and scraper.jpg'),quality=95)
print('px/cm',round(pxcm,2),'scraper scale',round(k,3))
