"""Rebuild a Gemini base from a live app cut-out: green above the worktop, magenta below, his art on top, on a 16:9 canvas
at 2x (2688 wide). For quick one-change Gemini edits of approved poses (31 Dec: the eye fix showed an edit keeps everything else).
  python3 tools/edit_base.py <pose e.g. bzfold1> <out.png>       (reads the app repo's image and its worktop row)"""
import sys,os,re,json
import numpy as np
from PIL import Image
APP='/home/claude/bazza-bakes'
k,out=sys.argv[1],sys.argv[2]
S=open(APP+'/index.html').read()
src=json.load(open(APP+'/check/stage.json'))[k]['src'].lstrip('/')
im=Image.open(os.path.join(APP,src)).convert('RGBA');w,h=im.size
mb=float(re.findall(r'\.'+k+r' \.bzfig\{margin-bottom:-([\d.]+)%',S)[-1]);rc=int(round(h-mb/100*w))
W,H=2688,1512;f=min(W*0.86/w,H*0.8/h)                         # art up to 86% wide, keep room round it
im=im.resize((int(w*f),int(h*f)),Image.LANCZOS);rc=int(rc*f)
CT=int(H*0.83)                                                  # the worktop row in the base, as in the approved takes
canvas=np.zeros((H,W,3),np.uint8);canvas[:CT]=[0,255,0];canvas[CT:]=[255,0,255]
base=Image.fromarray(canvas);x=(W-im.size[0])//2;y=CT-rc
base.paste(im,(x,y),im);base.save(out)
json.dump(dict(scale=f,x=x,y=y,ct=CT,ow=w,oh=h,hm0=json.load(open(APP+'/check/stage.json'))[k]['hm']),open(out+'.json','w'));print(out,base.size,'art at',x,y,'scale',round(f,3))
