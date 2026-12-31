"""#24 in the app: cut-outs of the approved chess master at the one Bazza scale, with the bowl kept in (Baz 31 Dec 11:36:
'the dough and the bowl are the constant' during bulk rise). Every option keeps him at the same size and the worktop where it is.
  python3 tools/chess_app_cut.py            -> build/24/app-<option>.png and the CSS for each (stage numbers in STAGE.md)
"""
import os,sys,json
import numpy as np
from PIL import Image
sys.argv=[sys.argv[0],'/dev/null'];KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B=np.array(Image.open(os.path.join(KIT,'library/approved-scenes/Chess against himself (A eye as drawn).png')).convert('RGB'))
H,W=B.shape[:2]
f=B.astype(float);r,g,b=f[...,0],f[...,1],f[...,2]
mag=(r>200)&(b>200)&(g<100);CT=int(np.argmax(mag[:,W-5]))
def cut(arr):
    f=arr.astype(float); r,g,b=f[...,0],f[...,1],f[...,2]
    mspill=np.clip(np.minimum(r,b)-g,0,None); gspill=np.clip(g-np.maximum(r,b),0,None)
    key=((g>180)&(r<120)&(b<120))|((r>200)&(b>200)&(g<100))
    alpha=np.clip(1-np.maximum(mspill,gspill)/110,0,1); alpha[key]=0
    f[...,0]-=mspill*0.5; f[...,2]-=mspill*0.5; f[...,1]-=gspill
    return np.dstack([np.clip(f,0,255).astype(np.uint8),(alpha*255).astype(np.uint8)])
RGBA=cut(B)
# the bowl: Gemini's own, at the size it drew it (bowl width 1.34 x his hair-to-moustache, the bulk-rise bowls in the app are
# 1.33 to 1.43; the 0.84 shrink in the master made it read small next to them, Baz 11:10 and 11:36)
SRC=np.array(Image.open(''+os.path.join(KIT,'library/approved-scenes/source/24 take 19 full size.jpg')+'').convert('RGB'))
F=SRC.shape[1]/1344.0; q=lambda v:int(round(v*F))   # positions written at 1344 wide
BX0,BX1,BY0,BY1=q(110),q(410),q(470),q(700)
bowl=cut(SRC[BY0:BY1,BX0:BX1]); bowl[...,3][(bowl[...,3]<40)]=0
# Gemini's own counter stroke runs either side of the bowl: take it out where green is above and magenta below (not the bowl)
_s=SRC[BY0:BY1,BX0:BX1].astype(int); _g=(_s[...,1]>160)&(_s[...,0]<140)&(_s[...,2]<140); _m=(_s[...,0]>180)&(_s[...,2]>180)&(_s[...,1]<120)
_ct=CT-BY0
for _x in range(bowl.shape[1]):
    if _g[_ct-q(12),_x] and _m[_ct+q(12),_x]: bowl[_ct-q(11):_ct+q(12),_x,3]=0
scene=RGBA.copy(); scene[q(455):q(700),q(100):q(420),3]=0               # the master's smaller bowl out
FOOT=int(np.where(bowl[...,3].any(1))[0].max())
def over(top,bot):
    a=top[...,3:4]/255.0; out=bot.copy().astype(float)
    out[...,:3]=top[...,:3]*a+bot[...,:3]*(1-a); out[...,3]=np.maximum(top[...,3],bot[...,3]); return out.astype(np.uint8)
def place(right,foot,behind=True):
    """bowl with its right edge at master x 'right' and its foot on master row 'foot'; the pieces stay in front of it"""
    layer=np.zeros_like(scene); h,w=bowl.shape[:2]; xs=np.where(bowl[...,3].any(0))[0]
    x0=right-xs.max(); y0=foot-FOOT; layer[y0:y0+h,x0:x0+w]=bowl
    return over(scene,layer) if behind else over(layer,scene)
# THE STAGE (tools/stage.py in the app): his hair-to-moustache is HM master px and must be 68 css px; the pose box in the app is
# 311 css wide starting 32 css in from the screen edge (at 375)
HM=195*F; K=HM/68.0; SCREEN=375; BOX0,BOXW=32,311
ELBOW=int(np.where(RGBA[...,3][:CT].any(0))[0].max())
opts={}
X0=ELBOW+int(12*K)-int(SCREEN*K)                              # his elbow 12 css in from the right of the screen
opts['left']=(place(q(405),q(676))[:,X0:X0+int(SCREEN*K)],0.0)       # bowl on the left, just short of the captured pieces, part off screen
opts['back']=(place(q(705),q(641))[:,X0:X0+int(SCREEN*K)],0.0)       # bowl at the back of the worktop, behind the board, beside him
out={}
for k,(a,screenx) in opts.items():
    ys=np.where(a[...,3].any(1))[0]; top,bot=ys.min(),ys.max()+1
    xr=np.where(a[...,3].any(0))[0].max()+2; a=a[top:bot,:xr]; w=a.shape[1]   # no clear margin on the right: the box must end
    # inside the screen at 393 and 430 too (the page edge is fixed px, the art is %), or the page scrolls sideways
    Image.fromarray(a).save(os.path.join(KIT,f'build/24/app-{k}.png'))
    out[k]=dict(left=round((screenx-BOX0)/BOXW*100,3),width=round(w/K/BOXW*100,3),mb=round((bot-CT)/w*100,3),hm=round(HM,1))
print(json.dumps(out)); json.dump(out,open(os.path.join(KIT,'build/24/app-css.json'),'w'))
