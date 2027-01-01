"""#36 take 3 paste-up, step 2 (1 Jan 23:00): his happy crescent eyes, cut from the approved First bite still (RULES 17: the change
made in pixels from approved art; the worded cheek puff failed on takes 1 and 2 and a pixel cheek swell read as a jowl, so the glee
goes in the eyes, which Gemini copies). Take 2's wide eyes (lid, pupil, lower line) are lifted out by component, First bite's
crescents and crow's feet set in at the same lens size, and the far lens where it sticks out past his face is filled white.
Run pasteup_36_t2.py 0 0 1 0 first (no cheek swell). Mock only."""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
base='library/pasteups/36 Crouch at size, cheeks puffed (mock).png'
a=np.array(Image.open(base).convert('RGB')).astype(int)
fb=np.array(Image.open('library/approved-scenes/First bite.jpeg').convert('RGB')).astype(int)
NAVY=[22,34,71]; S=0.92
def parts(img,box):
    x0,y0,x1,y1=box; d=img[y0:y1,x0:x1].max(2)<150; lab,n=nd.label(d); keep=np.zeros_like(d)
    for i,s in enumerate(nd.find_objects(lab),1):
        if s[0].start>0 and s[1].start>0 and s[0].stop<d.shape[0] and s[1].stop<d.shape[1]: keep|=lab==i   # not the lens frame
    return keep
for tbox,fbox,tc,fc in [((806,890,860,960),(736,516,842,574),(834,925),(801,545)),
                        ((929,890,973,957),(913,510,977,560),(951,922),(945,535))]:
    k=parts(a,tbox); k=nd.binary_dilation(k,iterations=2); z=a[tbox[1]:tbox[3],tbox[0]:tbox[2]]; z[k]=[255,255,255]
    f=parts(fb,fbox).astype(np.uint8)*255
    im=Image.fromarray(f).resize((round(f.shape[1]*S),round(f.shape[0]*S)),Image.LANCZOS); g=np.array(im)
    ox=round(tc[0]-(fc[0]-fbox[0])*S); oy=round(tc[1]-(fc[1]-fbox[1])*S); ys,xs=np.where(g>110)
    for y,x in zip(ys,xs): a[oy+y,ox+x]=NAVY
# the far lens: on each row, the green between his face edge and the lens's outer frame line becomes white
for y in range(886,972):
    row=a[y,970:1020]; dk=row.max(1)<150; runs=[];x=0
    while x<len(dk):
        if dk[x]:
            s0=x
            while x<len(dk) and dk[x]: x+=1
            runs.append((s0,x))
        else: x+=1
    if len(runs)>=2:
        for x in range(970+runs[0][1],970+runs[1][0]):
            if a[y,x,1]>170 and a[y,x,0]<120: a[y,x]=[255,255,255]
Image.fromarray(a.astype(np.uint8)).save('library/pasteups/36 Crouch at size, happy eyes (mock).png')
Image.fromarray(a.astype(np.uint8)).crop((650,820,1150,1120)).resize((1000,600)).save('/tmp/eyes36.png')
