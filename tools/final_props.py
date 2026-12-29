# Builds the final prop sheets from Baz's picks (29 Dec). One right version of each prop.
# One-off: built from the old mixed sheets (see git history before the 29 Dec clean-out). Do not rerun.
from PIL import Image
import numpy as np, json
from scipy import ndimage as ndi
L='library/props/'; G=(0,255,0)
out={k:(f,items) for k,f,items in json.load(open('/tmp/cat/boxes.json'))}
def clean(a, box=None):
    r,g,b=a[...,0],a[...,1],a[...,2]
    green=(g>180)&(r<120)&(b<120); mag=(r>110)&(b>110)&(g<205)&(abs(r-b)<70)&((r-g)>25)
    m=~green&~mag; m=ndi.binary_opening(m,iterations=2)
    lab,n=ndi.label(ndi.binary_dilation(m,iterations=10)); sizes=ndi.sum(m,lab,range(1,n+1))
    big=max(sizes); keep=np.zeros_like(m)
    for j in range(1,n+1):
        if sizes[j-1]>=0.08*big: keep|=(lab==j)
    keep=ndi.binary_fill_holes(ndi.binary_dilation(keep,iterations=2))
    rgb=a.copy(); rgb[~keep]=G; rgb[mag]=G
    ys,xs=np.where(keep); return Image.fromarray(rgb.astype('uint8')).crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def item(code):
    k,i=code[0],int(code[1:])-1; f,items=out[k]; x0,y0,x1,y1=items[i]
    return clean(np.asarray(Image.open(L+f).convert('RGB')).astype(int)[max(0,y0-12):y1+12,max(0,x0-12):x1+12])
def boxed(f,box): return clean(np.asarray(Image.open(L+f).convert('RGB').crop(box)).astype(int))
_a=np.asarray(Image.open(L+'7 Rest props sheet.jpg').convert('RGB').crop((1470,1215,1800,1375))).astype(int).copy()
_yy,_xx=np.mgrid[0:_a.shape[0],0:_a.shape[1]]
_X,_Y=_xx+1470,_yy+1215
_a[_Y < 1195+ (_X-1620)*100/280 + 32]=G   # everything above the pillow's bottom edge
pill_mask=clean(_a)
P=lambda c:item(c)
SHEETS={
 'Final props 1 Kitchen tools':[[P('K2'),P('K3'),P('T1'),P('T2')],[P('N5'),P('N6')],[P('K1'),P('K6'),P('K7'),P('T5'),P('T6')]],
 'Final props 2 Kitchen kit':[[P('K14'),P('K15'),P('K16'),P('K17'),P('K18')],[P('K19'),P('K20'),P('T3'),P('T4')]],
 'Final props 3 Chess':[[P('C1'),P('C2')]],
 'Final props 4 Rest moments':[[P('T7'),P('T8'),P('R11')],[P('R1'),Image.open('tools/assets/hardback navy.png').convert('RGB'),Image.open('tools/assets/hardback navy open.png').convert('RGB')]],
 'Final props 5 Rest moments':[[P('R5'),P('R6'),P('R7'),P('R9'),P('N1'),P('N2')]],
}
def build(rows):
    W,H=2688,1512; S=Image.new('RGB',(W,H),G); base={1:[1300],2:[700,1330],3:[520,960,1400]}[len(rows)]
    for r,row in enumerate(rows):
        gap=60; tot=sum(i.width for i in row)+gap*(len(row)-1); sc=1
        assert tot<=W-120, ('row too wide',tot)
        assert max(i.height for i in row)<=base[r]-(base[r-1] if r else 0)-20, 'row too tall'
        x=(W-int(tot*sc))//2
        for i in row:
            j=i.resize((int(i.width*sc),int(i.height*sc)),Image.LANCZOS); S.paste(j,(x,base[r]-j.height)); x+=j.width+int(gap*sc)
    return S
for n,rows in SHEETS.items(): build(rows).save(f'/tmp/fp/{n}.jpg',quality=92); print(n)
