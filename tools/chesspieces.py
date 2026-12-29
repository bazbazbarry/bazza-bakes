from PIL import Image, ImageDraw
import math
INK=(28,33,70); W=(255,255,255); G=(0,255,0); M=(255,0,255)
S=4  # supersample
SQ=100  # one square, px
def lathe(prof):
    # prof: list of (height above base, radius) from bottom to top, in squares
    L=[(-r,h) for h,r in prof]; R=[(r,h) for h,r in reversed(prof)]
    return L+R
P={
 'pawn':  [(0,.30),(.06,.30),(.10,.24),(.16,.17),(.22,.20),(.28,.14),(.34,.17),(.40,.12),(.46,.11),(.50,.17),(.62,.21),(.74,.20),(.84,.14),(.90,0)],
 'rook':  [(0,.30),(.06,.30),(.10,.24),(.18,.17),(.30,.13),(.55,.12),(.70,.15),(.82,.21),(.96,.25),(1.06,.25),(1.08,0)],
 'bishop':[(0,.30),(.06,.30),(.10,.24),(.18,.17),(.30,.14),(.62,.12),(.70,.17),(.76,.12),(.84,.13),(1.00,.15),(1.14,.12),(1.24,.07),(1.30,.09),(1.36,.08),(1.40,0)],
 'queen': [(0,.31),(.06,.31),(.10,.25),(.18,.18),(.34,.15),(.80,.13),(.88,.19),(.94,.14),(1.02,.15),(1.20,.18),(1.30,.13),(1.36,.15),(1.42,.10),(1.50,.11),(1.58,.06),(1.60,0)],
 'king':  [(0,.32),(.06,.32),(.10,.26),(.18,.19),(.36,.15),(.86,.13),(.94,.20),(1.00,.15),(1.08,.16),(1.30,.19),(1.40,.14),(1.46,.16),(1.52,.11),(1.56,.11)],
}
def draw_piece(dark,kind,scale=1.0):
    w=int(.9*SQ*S*scale); h=int(2.0*SQ*S*scale); im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    cx=w/2; base=h-6*S*scale; u=SQ*S*scale
    fill=INK if dark else W; line=(255,255,255) if dark else INK
    lw=int(5*S*scale)
    def pt(x,y): return (cx+x*u, base-y*u)
    if kind=='knight':
        prof=[(0,.30),(.06,.30),(.10,.24),(.16,.20),(.22,.20)]
        poly=[pt(-r,hh) for hh,r in prof]+[pt(r,hh) for hh,r in reversed(prof)]
        d.polygon(poly,fill=fill,outline=line,width=lw)
        # flat, blocky carved head: a squared muzzle, one mane notch, rounded crown
        head=[(-.20,.20),(-.20,.80),(-.14,1.05),(.02,1.22),(.16,1.20),(.22,1.10),(.22,.98),(.10,.98),(.16,.86),(.30,.80),(.30,.62),(.06,.66),(.14,.40),(.20,.20)]
        d.polygon([pt(x,y) for x,y in head],fill=fill,outline=line,width=lw)
        d.line([pt(-.02,1.02),pt(.05,1.04)],fill=line,width=lw)  # eye notch
        d.line([pt(-.20,.95),pt(-.08,.88)],fill=line,width=int(lw*.7))
    else:
        prof=P[kind]
        poly=[pt(-r,hh) for hh,r in prof]+[pt(r,hh) for hh,r in reversed(prof)]
        d.polygon(poly,fill=fill,outline=line,width=lw)
        # turned rings
        for hh,r in prof[1:-1]:
            pass
        if kind=='king':
            # simple blocky cross knob
            d.rectangle([pt(-.05,1.56)[0],pt(-.05,1.86)[1],pt(.05,1.56)[0],pt(.05,1.56)[1]],fill=fill,outline=line,width=lw)
            d.rectangle([pt(-.13,1.78)[0],pt(-.13,1.78)[1]-0.09*u,pt(.13,1.70)[0],pt(.13,1.70)[1]],fill=fill,outline=line,width=lw)
        if kind=='rook':
            a,b=pt(-.21,1.07),pt(.21,1.01); d.ellipse([a[0],a[1],b[0],b[1]],fill=line if not dark else (230,230,240),outline=line,width=lw)
        # base line and ring lines
        for hh in ({'pawn':[.06,.40],'rook':[.06],'bishop':[.06,.70,.76],'queen':[.06,.88,.94,1.36],'king':[.06,.94,1.00,1.46]}[kind]):
            r=dict(prof).get(hh,.15)
            d.line([pt(-r,hh),pt(r,hh)],fill=line,width=int(lw*.7))
    return im.resize((w//S,h//S),Image.LANCZOS)

