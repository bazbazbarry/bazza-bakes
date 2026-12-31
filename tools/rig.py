"""Measured mannequin for wireframes (30 Dec). Every grey figure in a layout is posed from these lengths, never drawn freehand.
Lengths in head heights (top of hair to chin = 1 head = 23 cm), from PROPORTIONS.md (measured from the approved stills)."""
import math
from PIL import ImageDraw
# 31 Dec: the approved stills measured short-armed and big-headed (arm 2.45 heads; a real man is about 3.3), Baz tested
# a Middle set (#22m, two takes, both failed) and chose to keep the approved proportions.
P_STILLS = dict(head_w=0.78, neck=0.18, shoulder_joint=1.05, shoulders=1.35, chest_w=1.15, chest_d=0.6, chin_waist=1.5,
         upper_arm=1.0, forearm=0.95, hand=0.5, hand_w=0.32, upper_t=0.3, fore_t=0.25)
P = dict(P_STILLS)   # 31 Dec 06:31: Baz chose A, the approved proportions are his standard. The Middle test set is kept below, never used.
P_MIDDLE = dict(head_w=0.78, neck=0.2, shoulder_joint=1.3, shoulders=1.7, chest_w=1.4, chest_d=0.75, chin_waist=1.95,
         upper_arm=1.2, forearm=1.05, hand=0.6, hand_w=0.36, upper_t=0.34, fore_t=0.28)
# 31 Dec: measured approved stills (Wiping the counter, Is it done, Reading a therapy book) have his head at 0.29 to 0.31 of the
# frame height, so plans draw his body at H = 0.30 x frame height (325 px in 1080). Gemini draws his head about 15 to 20% bigger
# than any plan (body sheet +18%, #22m take 1 +23%, #24 take 3 +17% over 0.34), so every plan draws the head at HEAD_DRAW x H.
PLAN_SCALE = 0.9
HEAD_DRAW = 1.0   # 31 Dec #24 take 14: a small head with true-size props made the bowl 20% too big against him. Heads and props stay
# true to each other; scale the whole plan instead (PLAN_SCALE). Was 0.8: 0.85 gave 0.33 of the frame in #24 take 4 against 0.30 wanted
BODY=(170,170,170); ARM=(140,140,140); HEAD=(150,150,150); FACE=(205,205,205); DARK=(70,70,70); HAND=(120,120,120)

def _pt(o, ang, L):
    a = math.radians(ang)       # 0 = straight down, positive = towards our right, angles in the picture plane
    return (o[0] + L*math.sin(a), o[1] + L*math.cos(a))

def limb(d, p, q, w, col):
    d.line([p, q], fill=col, width=int(w)); r = w/2
    for x, y in (p, q): d.ellipse((x-r, y-r, x+r, y+r), fill=col)

def arm(d, shoulder, H, a_upper, a_fore, a_hand=None, fore_scale=1.0, upper_scale=1.0, watch=False):
    """Angles in degrees from straight down (positive towards our right). *_scale < 1 shortens a part seen end-on (foreshortening)."""
    e = _pt(shoulder, a_upper, P['upper_arm']*H*upper_scale)
    w = _pt(e, a_fore, P['forearm']*H*fore_scale)
    limb(d, shoulder, e, P['upper_t']*H, ARM); limb(d, e, w, P['fore_t']*H, ARM)
    h = _pt(w, a_fore if a_hand is None else a_hand, P['hand']*H*0.85)
    limb(d, w, h, P['hand_w']*H, HAND)
    if watch:
        wx, wy = _pt(w, a_fore+180, 0.12*H); r = 0.09*H; d.ellipse((wx-r, wy-r, wx+r, wy+r), fill=DARK)
    return e, w, h

def figure(d, waist, H, view='front', lean=0, turn_face=0, arms=None):
    """waist = (x, y) of the middle of his waist. view: front | three_quarter | side. lean: degrees forward
    (positive leans his top towards our left, as when he faces our left). Returns joint positions."""
    span = {'front': 1.0, 'three_quarter': 0.78, 'side': 0.0}[view]
    tw = P['chest_w']*H*span + P['chest_d']*H*(1-span)            # torso width as seen
    sj = P['shoulder_joint']*H*span + P['chest_d']*0.6*H*(1-span)  # shoulder joint spacing as seen
    L = P['chin_waist']*H
    top = _pt(waist, 180 + lean, L*0.92)                            # base of the neck, the torso tipped by the lean
    a = math.radians(lean)
    nx, ny = math.cos(a), math.sin(a)                                # shoulder line direction, tipped with the lean
    ls = (top[0] - nx*sj/2, top[1] + ny*sj/2); rs = (top[0] + nx*sj/2, top[1] - ny*sj/2)
    poly = [(waist[0]-tw/2*0.92, waist[1]), (waist[0]+tw/2*0.92, waist[1]),
            (rs[0]+nx*0.12*H, rs[1]-ny*0.12*H+0.1*H), (rs[0], rs[1]-0.05*H), (ls[0], ls[1]-0.05*H), (ls[0]-nx*0.12*H, ls[1]+ny*0.12*H+0.1*H)]
    d.polygon(poly, fill=BODY)
    chin = _pt(top, 180 + lean, P['neck']*H)
    hc = _pt(chin, 180 + lean, H*HEAD_DRAW/2)
    Hd = H*HEAD_DRAW; hw = P['head_w']*Hd/2
    pts = []
    for i in range(80):
        t = 2*math.pi*i/80; x, y = hw*math.cos(t), Hd/2*math.sin(t)
        pts.append((hc[0] + x*math.cos(a) + y*math.sin(a), hc[1] - x*math.sin(a) + y*math.cos(a)))
    d.polygon(pts, fill=HEAD)
    fx = hc[0] - turn_face*hw*0.45
    d.ellipse((fx-hw*0.8, hc[1]-Hd*0.12, fx+hw*0.8, hc[1]+Hd*0.48), fill=FACE)
    return dict(ls=ls, rs=rs, head=hc, chin=chin, waist=waist, H=H)
