"""Put a one-change Gemini edit (made from tools/edit_base.py) back into the app at exactly the old place and size.
  python3 tools/edit_finish.py <pose e.g. bzfold1> <base.png> <gemini output> [--bowl PX]
The art is keyed (soft edge, no fringe), cropped to the box the old art had in the base, so the CSS needs no change;
stage.json gets the new hm (and the bowl width in the new image's px, measured on the take, if given)."""
import sys,os,json
import numpy as np
from PIL import Image
APP='/home/claude/bazza-bakes'
k,base,take=sys.argv[1:4];bowl=float(sys.argv[sys.argv.index('--bowl')+1]) if '--bowl' in sys.argv else None
meta=json.load(open(base+'.json'));st=json.load(open(APP+'/check/stage.json'));src=st[k]['src'].lstrip('/')
old=Image.open(os.path.join(APP,src));ow,oh=meta.get('ow',old.size[0]),meta.get('oh',old.size[1])   # the art size the base was made from
T=Image.open(take).convert('RGB');s=T.size[0]/2688.0
box=[meta['x']*s,meta['y']*s,(meta['x']+ow*meta['scale'])*s,(meta['y']+oh*meta['scale'])*s]
f=np.array(T.crop(tuple(int(round(v)) for v in box))).astype(float);r,g,b=f[...,0],f[...,1],f[...,2]
mspill=np.clip(np.minimum(r,b)-g,0,None);gspill=np.clip(g-np.maximum(r,b),0,None)
key=((g>180)&(r<120)&(b<120))|((r>200)&(b>200)&(g<100))
alpha=np.clip(1-np.maximum(mspill,gspill)/110,0,1);alpha[key]=0
f[...,0]-=mspill*0.5;f[...,2]-=mspill*0.5;f[...,1]-=gspill
out=Image.fromarray(np.dstack([np.clip(f,0,255).astype(np.uint8),(alpha*255).astype(np.uint8)]))
nw=out.size[0];old.save('/tmp/'+os.path.basename(src)+'.before.png');out.save(os.path.join(APP,src))
st[k]['hm']=round(meta['hm0']*nw/ow,1) if 'hm0' in meta else round(st[k]['hm']*nw/old.size[0],1)
if bowl: st[k]['bowl']=bowl
json.dump(st,open(APP+'/check/stage.json','w'),indent=1)
print(k,'was',ow,'px wide, now',nw,'; hm',st[k]['hm'],'; bowl',st[k].get('bowl'))
