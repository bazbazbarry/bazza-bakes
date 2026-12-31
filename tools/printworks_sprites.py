"""Cut his Printworks pieces out of the approved line-up (library/props/Printworks pieces.png, from Final props 3) as clean
sprites, so plans can stand the real pieces on the board (RULES 14: never stand-in pieces). White pieces are cut from the front
row; navy pieces are the same cut-outs with navy and white swapped, as the set's dark pieces are drawn on the sheet.
Writes library/props/printworks/<w|b><K|Q|R|B|N|P>.png"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A=np.asarray(Image.open(os.path.join(KIT,'library/props/Printworks pieces.png')).convert('RGB')).astype(int)
H,W,_=A.shape
white=(A.min(2)>185); navy=(A[...,0]<110)&(A[...,1]<110)&(A[...,2]<150)
COLS={'P':(62,182,270),'R':(236,368,222),'N':(418,558,212),'B':(598,728,163),'Q':(778,908,130),'K':(953,1088,92)}
out=os.path.join(KIT,'library/props/printworks'); os.makedirs(out,exist_ok=True)
for k,(x0,x1,top) in COLS.items():
    lab,n=ndimage.label(white)
    keep=np.zeros_like(white)
    cx=(x0+x1)//2
    for y in range(top+4,472,2):
        for x in (cx-12,cx,cx+12):
            l=lab[y,x]
            if l and not keep[lab==l].any():
                ys,xs=np.where(lab==l)
                if xs.min()>=x0-4 and xs.max()<=x1+4: keep|=lab==l
    keep=ndimage.binary_fill_holes(ndimage.binary_dilation(keep,iterations=7))
    keep[:, :x0-6]=False; keep[:, x1+6:]=False; keep[:top-6]=False
    ys,xs=np.where(keep); y0,y1,xa,xb=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    rgb=np.where(white[...,None],255,np.where(navy[...,None],[31,41,74],A)).astype(np.uint8)
    for side,img in (('w',rgb),('b',np.where(white[...,None],np.array([31,41,74],np.uint8),np.where(navy[...,None],np.uint8(255),rgb)).astype(np.uint8))):
        rgba=np.dstack([img,(keep*255).astype(np.uint8)])[y0:y1,xa:xb]
        Image.fromarray(rgba).save(os.path.join(out,f'{side}{k}.png'))
sheet=Image.new('RGB',(1300,520),(0,255,0)); x=10
for side in 'wb':
    for k in 'PRNBQK':
        s=Image.open(os.path.join(out,f'{side}{k}.png')); s.thumbnail((100,240)); sheet.paste(s,(x,(1 if side=='w' else 0)*0+10+(0 if side=='w' else 260)),s); x+=105
    x=10
sheet.save('/tmp/sprites.png'); print('ok')
