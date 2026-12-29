from PIL import ImageFont
from kit import *
import os
LIB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','library')+'/'
SC={k:LIB+'approved-scenes/'+v for k,v in {'done':'Is it done.jpeg','cool':'Out to cool.jpeg','cut':'Cool enough to cut.jpeg','bite':'First bite.jpeg'}.items()}
CT=1300
HG=(160,160,160)
def scene(k): return Image.open(SC[k]).convert('RGBA')
def bg_fill(im,box):
    """fill a box with the background: green above the counter, magenta below"""
    d=ImageDraw.Draw(im); x0,y0,x1,y1=box
    if y0<CT: d.rectangle((x0,y0,x1,min(y1,CT-1)),fill=G)
    if y1>=CT: d.rectangle((x0,max(y0,CT),x1,y1),fill=M)
def sheet(name): return Image.open(LIB+'props/'+name).convert('RGB')
def cut(name,box,w=None,h=None,fill=True):
    p=key_green(sheet(name).crop(box))
    a=np.array(p); r,g,b=a[...,0].astype(int),a[...,1].astype(int),a[...,2].astype(int)
    a[...,3]=np.where((r>150)&(b>150)&(g<150),0,a[...,3]); p=Image.fromarray(a)
    if fill: p=fill_inside(p)
    bb=p.getbbox(); p=p.crop(bb)
    if w: p=p.resize((w,int(p.height*w/p.width)),Image.LANCZOS)
    elif h: p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS)
    return p
def bowlcap(w=520):
    im=Image.open('/home/claude/gem/pasteups/_21_latest_take.jpg').convert('RGB').crop((60,1000,640,1452))
    p=key_green(im); a=np.array(p); r,g,b=a[...,0].astype(int),a[...,1].astype(int),a[...,2].astype(int)
    a[...,3]=np.where((r>200)&(b>200)&(g<100),0,a[...,3]); p=Image.fromarray(a); p=p.crop(p.getbbox())
    return p.resize((w,int(p.height*w/p.width)),Image.LANCZOS)
def grey_limb(im,pts,w=135): limb(im,pts,width=w)
def grey_hand(im,c,r=80): hand(im,c,r=r)
def put_base(im,p,cx,base_y): im.alpha_composite(p,(int(cx-p.width/2),int(base_y-p.height)))
def save(im,name):
    im.convert('RGB').save(f'/home/claude/gem/pasteups/{name}.jpg',quality=90)
    im.convert('RGB').resize((1280,720)).save(f'/tmp/{name}.jpg')

def clear_cut_lower_hand(im):
    """remove his lower (left, watch) hand from the Cool enough to cut base"""
    d=ImageDraw.Draw(im); S=2.1
    d.polygon([(int(925*S),int(495*S)),(int(1075*S),int(495*S)),(int(1080*S),int(580*S)),(int(930*S),int(580*S))],fill=(255,255,255))

HEAD0=0.95  # canonical scale, relative to First bite (lens height measured on each approved still)
HEADS={'bite':1.0,'done':0.9,'cut':1.1,'cool':1.0}  # his scale in each approved still, relative to First bite
BOWLW=549  # bowl + cap width at canonical scale (matches #21 relative to him)
def norm_scene(k, anchor_x):
    """rescale an approved scene so his head is HEAD0 tall, scaling about (anchor_x, CT)"""
    im=scene(k); f=HEAD0/HEADS[k]
    if abs(f-1)<0.01: return im
    big=im.resize((int(im.width*f),int(im.height*f)),Image.LANCZOS)
    out=Image.new('RGBA',im.size,G+(255,)); ImageDraw.Draw(out).rectangle((0,CT,im.width,im.height),fill=M)
    ox=int(anchor_x-anchor_x*f); oy=int(CT-CT*f)
    out.alpha_composite(big,(max(ox,0),max(oy,0)),(max(-ox,0),max(-oy,0)))
    return out

def T(k,ax):
    """map a point given in 1280-wide coords of the ORIGINAL approved still to full-size coords of its normalised version"""
    f=HEAD0/HEADS[k]
    def t(x,y):
        X=x*2.1; Y=y*2.1
        return (int(ax+(X-ax)*f), int(CT+(Y-CT)*f))
    return t,f
