import re, os
import numpy as np
from PIL import Image
APP='/home/claude/bazza-bakes'; KIT='/home/claude/posekit/library/approved-scenes'
s=open(f'{APP}/index.html').read()
LIVE={1:'bzfeed',2:'bzrise',3:'bznight',42:'bzback',4:'bzfloat',5:'bzrest',6:'bzsalt',7:'bzfold',8:'bzwait',9:'bzpoke',10:'bzshape',11:'bzpeek',
      12:'bztimer',13:'bzsmell',14:'bzscore',15:'bzlidoff',24:'bzchess',25:'bzsleep',26:'bzcritic',30:'bzscrape',31:'bzpaper',32:'bzday1',
      33:'bzday2',34:'bzbin',35:'bzpong',40:'bzkill',37:'bzfold1',38:'bzfold2',39:'bzfold3',16:'bzdone2',17:'bzcool2',18:'bzcut2',19:'bzbite',21:'bzwipe',22:'bzbook',27:'bzdisco',36:'bzparty'}
STILL={}
S=3; SW=375*S; SH=round(SW*0.78); WT=round(SH*0.84)            # a 375 screen at 3x: tall enough for the tallest pose, same for every pose
GREEN=(0,255,0); MAG=(255,0,255)
def live(c):
    lw=re.findall(r'\.'+c+r'\{left:([-\d.]+)%!important;width:([\d.]+)%!important\}',s)[-1]
    mb=float(re.findall(r'\.'+c+r' \.bzfig\{margin-bottom:([-\d.]+)%',s)[-1])
    src=re.findall(r'class="bzpose '+c+r'"[^>]*><div class="bzfig"><img src="[^"]+"[^>]*data-still="([^"?]+)',s)[-1]
    im=Image.open(APP+src).convert('RGBA'); left,width=float(lw[0]),float(lw[1])
    pw=311*S*width/100; x=32*S+311*S*left/100; h=pw*im.height/im.width; below=-mb/100*pw
    cv=Image.new('RGB',(SW,SH),GREEN); cv.paste(MAG,(0,WT,SW,SH))
    im=im.resize((round(pw),round(h)),Image.LANCZOS); cv.paste(im,(round(x),round(WT+below-h)),im)
    return cv
out={}
for n,c in LIVE.items():
    if '.'+c+'{' not in s: print('not in the app yet:',c); continue
    out[n]=live(c)
import numpy as np
for n,im in out.items():
    a=np.asarray(im).astype(int); g=(a[...,1]>200)&(a[...,0]<60)&(a[...,2]<60); rows=np.where(~g[:WT].all(1))[0]
    if len(rows) and rows[0]<8: print('cut at top',n)
for n,f in STILL.items():
    im=Image.open(f'{KIT}/{f}').convert('RGB'); im.thumbnail((1200,1200)); out[n]=im
t=open('index.html').read()
for n,im in out.items():
    fn=f'a/s{n:02d}.webp'; im.save(fn,quality=84)
    m=re.search(r"(\{n:"+str(n)+r",[^\n]*?still:')([^']*)(')",t)
    if m:
        v=re.search(r"\?v=(\d+)",m.group(2)); nv=(int(v.group(1))+1) if v else 2
        t=t[:m.start(2)]+f'{fn}?v={nv}'+t[m.end(2):]
    else: print('no still field for',n)
open('index.html','w').write(t); print('updated',len(out))
