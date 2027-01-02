"""THE FACE RULER (2 Jan, after Baz: 'the jar and bowl feel huge against him ... determine the best approach and system').
Sizes him by his FACE, never by his hair. hm (hair top to moustache) swings with hair volume, a tipped head, a crouch or a lean,
so on the live stage his face ran from 0.79 to 1.24 of standard. Props fitted to other pages' pixels copied those errors.
F = sqrt(moustache width / 25.0 css  *  brow top to moustache bottom / 40.7 css), both at 375 on the tracker stills
(medians of the 34 live poses). Leave out a measure something covers (e.g. the #36 horn over the moustache). Standard F = 1.00 +-6%.
Props are sized as (table below) x F of the image they sit in: never copied from another page's pixels.
Run on tracker stills (375 at 3x, worktop 737):  python3 tools/face_ruler.py  (writes /tmp/mous.json and a check sheet)
"""
PROPS_AT_F1={'kilner_jar_width':39.5,'big_bowl_width':81,'float_glass_width':27,'small_bowl_width':38}
# pot: Timer 70 vs Lid off 83 at F=1, undecided (real 24 cm Le Creuset says about 88 body)
MW_CSS=25.0; BH_CSS=40.7
import numpy as np, glob, json, sys
from PIL import Image, ImageDraw
from scipy import ndimage as nd
def mous(p,dbg=None):
    im=Image.open(p).convert('RGB'); A=np.asarray(im).astype(int)
    navy=A.sum(2)<260
    sol=nd.binary_opening(navy,structure=np.ones((7,7)))
    lab,n=nd.label(sol); C=[]
    for i,s in enumerate(nd.find_objects(lab)):
        h=s[0].stop-s[0].start; w=s[1].stop-s[1].start; ar=(lab[s]==i+1).sum()
        if 30<=w<=130 and 8<=h<=55 and w/h>1.7 and ar>0.4*w*h: C.append(dict(x0=s[1].start,x1=s[1].stop,y0=s[0].start,y1=s[0].stop,a=int(ar),i=i+1))
    best=None
    for m in C:
        brows=[b for b in C if b is not m and 30<=m['y0']-b['y1']<=150 and b['x1']>m['x0']-60 and b['x0']<m['x1']+60]
        if brows:
            sc=m['a']
            if not best or sc>best[0]['a']: best=(m,brows)
    if not best: return None
    m=best[0]
    # true width: widest row of the blob (solid pixels of navy within bbox rows)
    blob=(lab==m['i'])
    widths=[np.ptp(np.where(blob[y])[0]) for y in range(m['y0'],m['y1']) if blob[y].any()]
    thick=np.median([blob[:,x].sum() for x in range(m['x0'],m['x1']) if blob[:,x].any()])
    return dict(w=max(widths)+1,t=float(thick),m=m,br=min(b['y0'] for b in best[1]))
if __name__=='__main__':
    ps=sorted(glob.glob('a/s[0-9][0-9].webp'))+['a/s36-take5.png','a/s22-take18.png']
    out={}; tiles=[]
    for p in ps:
        r=mous(p)
        k=p[2:].split('.')[0]
        if not r: print(k,'none'); continue
        out[k]=r; m=r['m']
        im=Image.open(p).convert('RGB'); cx=(m['x0']+m['x1'])//2
        t=im.crop((cx-120,m['y0']-170,cx+120,m['y1']+40)); d=ImageDraw.Draw(t)
        d.rectangle((m['x0']-cx+120,170,m['x1']-cx+120,m['y1']-m['y0']+170),outline='red',width=2)
        d.rectangle((0,0,140,16),fill='black'); d.text((3,2),f"{k} {r['w']/3:.1f} t{r['t']/3:.1f}",fill='white'); tiles.append(t)
        print(f"{k:11s} moustache {r['w']/3:5.1f} css wide, {r['t']/3:4.1f} thick, brow-top->mous-bottom {(m['y1']-r['br'])/3:5.1f}")
    json.dump(out,open('/tmp/mous.json','w'),default=int)
    cols=8; th=max(t.height for t in tiles)
    S=Image.new('RGB',(cols*240,((len(tiles)+cols-1)//cols)*th),'white')
    for k,t in enumerate(tiles): S.paste(t,((k%cols)*240,(k//cols)*th))
    S.save('/tmp/mous.png')
