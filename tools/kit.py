from PIL import Image, ImageDraw, ImageOps
import numpy as np, math
G=(0,255,0); M=(255,0,255); INK=(28,33,70); W=(255,255,255); GR=(185,185,185)
CT=925
def new():
    im=Image.new('RGBA',(1920,1080),G+(255,)); d=ImageDraw.Draw(im); d.rectangle((0,CT,1920,1080),fill=M); return im
def key_white(im):
    a=np.array(im.convert('RGBA')).astype(int); lum=a[...,:3].mean(2)
    a[...,3]=np.clip((255-lum)*4,0,255); return Image.fromarray(a.astype('uint8'))
def key_green(im):
    a=np.array(im.convert('RGBA')).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    bg=(g>180)&(r<120)&(b<120); mg=(r>200)&(b>200)&(g<100); a[...,3]=np.where(bg|mg,0,255); return Image.fromarray(a.astype('uint8'))
def fill_inside(im):
    from scipy.spatial import ConvexHull
    a=np.array(im); alpha=a[...,3]>60
    ys,xs=np.where(alpha); pts=np.c_[xs,ys]
    hull=ConvexHull(pts); poly=[tuple(pts[i]) for i in hull.vertices]
    base=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(base).polygon(poly,fill=(255,255,255,255))
    base.alpha_composite(im); return base
HEADSRC=Image.open('/home/claude/gem/library/character/1 Character head front.png').convert('RGB').crop((0,25,595,470))
def head(im,cx,chin_y,H=320,rot=0,flip=False):
    h=key_white(HEADSRC); h=fill_inside(h)
    s=H/h.height; h=h.resize((int(h.width*s),int(h.height*s)),Image.LANCZOS)
    if flip: h=ImageOps.mirror(h)
    if rot: h=h.rotate(rot,resample=Image.BICUBIC,expand=True)
    im.alpha_composite(h,(int(cx-h.width/2),int(chin_y-h.height)))
PROPS=Image.open('/home/claude/gem/library/props/5 Loaf props.jpg').convert('RGB')
def prop(box,w=None,flipv=False,rot=0,ellipse=None):
    p=key_green(PROPS.crop(box))
    if ellipse:
        m=Image.new('L',p.size,0); ImageDraw.Draw(m).ellipse(ellipse,fill=255); a=np.array(p); a[...,3]=np.minimum(a[...,3],np.array(m)); p=Image.fromarray(a)
    p=fill_inside(p)
    if w: s=w/p.width; p=p.resize((int(p.width*s),int(p.height*s)),Image.LANCZOS)
    if flipv: p=ImageOps.flip(p)
    if rot: p=p.rotate(rot,resample=Image.BICUBIC,expand=True)
    return p
def put(im,p,cx,cy): im.alpha_composite(p,(int(cx-p.width/2),int(cy-p.height/2)))
def poly(im,pts,fill=GR,w=0):
    d=ImageDraw.Draw(im); d.polygon(pts,fill=fill)
    if w: d.line(pts+[pts[0]],fill=INK,width=w,joint='curve')
def limb(im,pts,width=70):
    d=ImageDraw.Draw(im)
    d.line(pts,fill=(150,150,150),width=width,joint='curve')
    for p in pts[1:-1]: d.ellipse((p[0]-width/2,p[1]-width/2,p[0]+width/2,p[1]+width/2),fill=(150,150,150))
def hand(im,c,r=42,rot=0):
    d=ImageDraw.Draw(im); x,y=c; d.ellipse((x-r,y-r*0.85,x+r,y+r*0.85),fill=(150,150,150))
def watch(im,c,ang=0):
    d=ImageDraw.Draw(im); x,y=c; d.rectangle((x-16,y-26,x+16,y+26),fill=INK)
def torso(im,cx,sy,sw=420,lean=0):
    # shirt
    x1=cx-sw/2; x2=cx+sw/2
    poly(im,[(x1,sy+30),(cx-50,sy),(cx+50,sy),(x2,sy+30),(x2+15+lean,CT),(x1-15+lean,CT)])
    d=ImageDraw.Draw(im)
    poly(im,[(cx-115+lean*0.3,sy+120),(cx+115+lean*0.3,sy+120),(cx+125+lean*0.8,CT),(cx-125+lean*0.8,CT)],fill=(165,165,165))
def thermo(im,tip,angle_deg,length=190):
    # handle + screen + probe; angle 90 = pointing down from handle to tip
    d=ImageDraw.Draw(im); a=math.radians(angle_deg); tx,ty=tip
    hx=tx-math.cos(a)*length; hy=ty-math.sin(a)*length
    d.line([(tx,ty),(hx,hy)],fill=INK,width=6)
    L=150; W2=34; ex=hx-math.cos(a)*L; ey=hy-math.sin(a)*L
    px,py=-math.sin(a)*W2,math.cos(a)*W2
    pts=[(hx+px,hy+py),(ex+px,ey+py),(ex-px,ey-py),(hx-px,hy-py)]
    d.polygon(pts,fill=INK)
    sx=(hx+ex)/2; sy=(hy+ey)/2; spx,spy=px*0.55,py*0.55; sl=40
    s=[(sx+math.cos(a)*sl+spx,sy+math.sin(a)*sl+spy),(sx-math.cos(a)*sl+spx,sy-math.sin(a)*sl+spy),(sx-math.cos(a)*sl-spx,sy-math.sin(a)*sl-spy),(sx+math.cos(a)*sl-spx,sy+math.sin(a)*sl-spy)]
    d.polygon(s,fill=W)

def thermo_hinged(im,tip,probe_len,unit_ang,unit_len=230):
    # probe straight down into the loaf, folding unit hinged at the top of the probe
    d=ImageDraw.Draw(im); tx,ty=tip; hx,hy=tx,ty-probe_len
    d.line([(tx,ty),(hx,hy)],fill=(120,120,130),width=7)
    a=math.radians(unit_ang); ex=hx+math.cos(a)*unit_len; ey=hy+math.sin(a)*unit_len
    W2=30; px,py=-math.sin(a)*W2,math.cos(a)*W2
    d.polygon([(hx+px,hy+py),(ex+px,ey+py),(ex-px,ey-py),(hx-px,hy-py)],fill=INK)
    d.ellipse((hx-22,hy-22,hx+22,hy+22),fill=INK)  # hinge knuckle
    sx=hx+math.cos(a)*unit_len*0.38; sy=hy+math.sin(a)*unit_len*0.38; sl=38
    spx,spy=px*0.6,py*0.6
    d.polygon([(sx+math.cos(a)*sl+spx,sy+math.sin(a)*sl+spy),(sx-math.cos(a)*sl+spx,sy-math.sin(a)*sl+spy),(sx-math.cos(a)*sl-spx,sy-math.sin(a)*sl-spy),(sx+math.cos(a)*sl-spx,sy+math.sin(a)*sl-spy)],fill=(255,170,60))
    return (sx,sy),(ex,ey)

def ghost_head(im,c,w=245,h=300,rot=0,face_dx=0.22):
    # grey head at true size; lighter face panel shows which way he faces
    hd=Image.new('RGBA',(w+40,h+40),(0,0,0,0)); g=ImageDraw.Draw(hd)
    g.ellipse((20,20,20+w,20+h),fill=(150,150,150,255))
    fx=20+w*face_dx; g.ellipse((fx+w*0.12,20+h*0.22,fx+w*0.78,20+h*0.95),fill=(205,205,205,255))
    hd=hd.rotate(rot,resample=Image.BICUBIC,expand=True)
    im.alpha_composite(hd,(int(c[0]-hd.width/2),int(c[1]-hd.height/2)))

def dashed(im,a,b,col=(255,255,255),w=6,seg=22):
    d=ImageDraw.Draw(im); L=math.dist(a,b); n=int(L/seg)
    for i in range(0,n,2):
        p=(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n); q=(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n)
        d.line([p,q],fill=col,width=w)

def thermo_fork(im,grip,hinge,tip):
    # unit runs from his hand out to the hinge, probe bends down from the hinge into the loaf
    d=ImageDraw.Draw(im)
    d.line([hinge,tip],fill=(120,120,130),width=7)
    (gx,gy),(hx,hy)=grip,hinge; a=math.atan2(hy-gy,hx-gx); W2=30
    px,py=-math.sin(a)*W2,math.cos(a)*W2
    d.polygon([(gx+px,gy+py),(hx+px,hy+py),(hx-px,hy-py),(gx-px,gy-py)],fill=INK)
    d.ellipse((hx-22,hy-22,hx+22,hy+22),fill=INK)
    L=math.dist(grip,hinge); sx=gx+math.cos(a)*L*0.55; sy=gy+math.sin(a)*L*0.55; sl=36; spx,spy=px*0.6,py*0.6
    d.polygon([(sx+math.cos(a)*sl+spx,sy+math.sin(a)*sl+spy),(sx-math.cos(a)*sl+spx,sy-math.sin(a)*sl+spy),(sx-math.cos(a)*sl-spx,sy-math.sin(a)*sl-spy),(sx+math.cos(a)*sl-spx,sy+math.sin(a)*sl-spy)],fill=(255,170,60))
    return (sx,sy)

def from_navy(im, grow=6):
    """Cut a white-on-navy live-art crop out of its navy background, keeping its navy outlines."""
    from scipy import ndimage
    a=np.array(im.convert('RGB')).astype(int); lum=a.mean(2)
    fg=lum>120
    fg=ndimage.binary_fill_holes(ndimage.binary_closing(fg,iterations=3))
    fg=ndimage.binary_dilation(fg,iterations=grow)
    out=np.dstack([a,(fg*255)]).astype('uint8')
    o=Image.fromarray(out,'RGBA')
    # navy in the live art -> the ink used on green builds
    return o
