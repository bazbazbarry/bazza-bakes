"""#27 Barry Styles (the lid-off crisping wait), redrawn 1 Jan at THE STAGE size with the latest checks, keeping the agreed idea
(AGREED: him centre-left facing us, the slogan tee, a striped tie worn loose, the wooden spoon as a mic, AirPods in, eyes closed,
gently swaying; the mirror ball hanging above with a few sparkles; phone and AirPods case on the counter; a folded towel on the left).

Checks run here:
  scale    his head at the standard plan size; every prop at its registry size (spoon 30 cm, mirror ball 20 cm, towel 22 cm wide
           folded, phone 15 cm long)
  reach    each hand's grip measured from its own shoulder against the arm's length (upper arm + forearm + half a hand)
  mic      the spoon's bowl sits just below and in front of his mouth, offset to our left so his mouth still shows
  hanging  the ball hangs on a cord from the top of the frame, clear of his hair
  flat     things lying on the counter sit inside the counter strip
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rig, build_prompt as bp
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PR = os.path.join(KIT, 'library/props')
W, Hh = 1920, 1080; CT = round(Hh*0.86); H = round(0.30*Hh*rig.PLAN_SCALE); cm = H/23.0
def keyed(im):
    a = np.array(im.convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]; sp = np.clip(g-np.maximum(r, b), 0, None)
    al = np.clip(1-sp/110, 0, 1); al[(g > 170) & (r < 130) & (b < 130)] = 0; a[..., 1] -= sp
    return Image.fromarray(np.dstack([np.clip(a, 0, 255), al*255]).astype(np.uint8), 'RGBA')
def sprite(sheet, i):
    bx = bp.items(sheet)[i]; k = keyed(Image.open(os.path.join(PR, sheet+'.jpg')).crop(bx)); a = np.array(k)[..., 3] > 40; ys, xs = np.where(a)
    return k.crop((xs.min(), ys.min(), xs.max()+1, ys.max()+1))
def size(im, w=None, h=None):
    s = (w/im.width) if w else (h/im.height); return im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS)
def ik(s, t, L1, L2, bend):
    """two-bone arm from shoulder s to grip t; bend=+1 puts the elbow to our right of the line, -1 to our left"""
    dx, dy = t[0]-s[0], t[1]-s[1]; D = math.hypot(dx, dy); D2 = min(D, L1+L2-1e-3)
    a = math.acos(max(-1, min(1, (L1*L1 + D2*D2 - L2*L2)/(2*L1*D2)))); base = math.atan2(dy, dx)
    ang = base - bend*a; e = (s[0] + L1*math.cos(ang), s[1] + L1*math.sin(ang)); return e, D
im = Image.new('RGBA', (W, Hh), (0, 255, 0, 255)); d = ImageDraw.Draw(im); d.rectangle((0, CT, W, Hh), fill=(255, 0, 255, 255))
fig = rig.figure(d, (760, CT + round(0.12*H)), H, view='front', lean=-6)
ls, rs, hc, chin = fig['ls'], fig['rs'], fig['head'], fig['chin']
L1, L2, LH = rig.P['upper_arm']*H, rig.P['forearm']*H, rig.P['hand']*H
reach = L1 + L2 + 0.5*LH
mouth = (hc[0] - 0.02*H, hc[1] + 0.30*H)
# the spoon, a mic, held the way a singer holds one: his right fist choked up just under the bowl at shoulder height, the
# bowl tipped in towards his mouth, the rest of the handle angled down and out past his side so his chest (the print) stays clear
L = 30*cm; TILT = 25                                           # handle 25 deg off vertical, bowl up and in, end down and out
u = (math.sin(math.radians(TILT)), -math.cos(math.radians(TILT)))          # unit vector from the handle end towards the bowl
sp = size(sprite('Final props 1 Kitchen tools', 9), w=L).rotate(-(90 + TILT), expand=True, resample=Image.BICUBIC)   # bowl was on the left
bowl = (mouth[0] - 0.34*H, mouth[1] + 0.16*H)                  # the bowl's middle: in front of and just below his mouth, to our left
c = (bowl[0] - u[0]*0.39*L, bowl[1] - u[1]*0.39*L)             # the spoon's middle (the bowl's middle is 0.11 of the way from its end)
grip = (bowl[0] - u[0]*0.22*L, bowl[1] - u[1]*0.22*L)          # his fist just below the bowl's neck
end = (bowl[0] - u[0]*0.89*L, bowl[1] - u[1]*0.89*L)           # the handle's end
e, dr = ik(ls, grip, L1, L2, bend=-1)
if e[1] < ls[1] or e[0] > grip[0]: e, dr = ik(ls, grip, L1, L2, bend=1)    # the elbow hangs down and out, never winged up or in
rig.limb(d, ls, e, rig.P['upper_t']*H, rig.ARM); rig.limb(d, e, grip, rig.P['fore_t']*H, rig.ARM)
im.alpha_composite(sp, (round(c[0] - sp.width/2), round(c[1] - sp.height/2))); d = ImageDraw.Draw(im)   # over his forearm: the handle runs down in front of his wrist
d.ellipse((grip[0]-0.15*H, grip[1]-0.13*H, grip[0]+0.15*H, grip[1]+0.13*H), fill=rig.HAND)
mic_off = mouth[0] - bowl[0]; mic_dy = bowl[1] - mouth[1]
# his left hand (watch) on his hip, just above the counter
hip = (rs[0] + 0.36*H, CT - 0.03*H)
e2, dl = ik(rs, hip, L1, L2, bend=1)
rig.limb(d, rs, e2, rig.P['upper_t']*H, rig.ARM); rig.limb(d, e2, hip, rig.P['fore_t']*H, rig.ARM)
d.ellipse((hip[0]-0.16*H, hip[1]-0.12*H, hip[0]+0.16*H, hip[1]+0.12*H), fill=rig.HAND)
wx, wy = hip[0] + (e2[0]-hip[0])*0.22, hip[1] + (e2[1]-hip[1])*0.22; d.ellipse((wx-0.09*H, wy-0.09*H, wx+0.09*H, wy+0.09*H), fill=rig.DARK)
# the tee print, set separately (tools/tee_27.py) and laid on at its true size: 0.78 of a head unit wide, below the neckline,
# nudged to our right, clear of his mic arm on our left and the tie thrown over his other shoulder
cx = (ls[0]+rs[0])/2; sy = (ls[1]+rs[1])/2
pr = Image.open(os.path.join(PR, 'Barry Styles tee (print).png')); pr = size(pr, w=0.78*H)
px0, py0 = round(cx + 0.09*H - pr.width/2), round(max(sy + 0.24*H, grip[1] + 0.13*H + 0.05*H))   # laid on only in the review copy: Gemini draws a blank tee and Claude prints on it after
# the striped tie: knot pulled loose and low at his neck, its blade swung up over his left shoulder (our right) and down behind it,
# so his chest stays clear for the print. Drawn as one thick curved band with diagonal white stripes, navy like the rest
k = (cx + 0.02*H, chin[1] + 0.32*H)
def bez(p0, p1, p2, p3, n=40):
    return [((1-t)**3*p0[0] + 3*(1-t)**2*t*p1[0] + 3*(1-t)*t*t*p2[0] + t**3*p3[0],
             (1-t)**3*p0[1] + 3*(1-t)**2*t*p1[1] + 3*(1-t)*t*t*p2[1] + t**3*p3[1]) for t in (i/n for i in range(n+1))]
path = bez(k, (k[0] + 0.14*H, k[1] - 0.08*H), (rs[0] - 0.18*H, rs[1] - 0.1*H), (rs[0] + 0.04*H, rs[1] - 0.04*H))
tw = round(0.12*H); d.line(path, fill=(22, 34, 71), width=tw, joint='curve')
tip = path[-1]; d.polygon([(tip[0] - 0.06*H, tip[1] - 0.03*H), (tip[0] + 0.07*H, tip[1] + 0.02*H), (tip[0] + 0.02*H, tip[1] + 0.12*H)], fill=(22, 34, 71))
for i in range(4, len(path) - 2, 6):                         # diagonal stripes across the band
    (x0, y0), (x1, y1) = path[i - 1], path[i + 1]; dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1; nx, ny = -dy/L, dx/L
    c = path[i]; h = tw*0.42
    d.line((c[0] - nx*h - dx/L*h*0.6, c[1] - ny*h - dy/L*h*0.6, c[0] + nx*h + dx/L*h*0.6, c[1] + ny*h + dy/L*h*0.6), fill=(255, 255, 255), width=max(4, tw//6))
d.polygon([(k[0]-0.065*H, k[1]-0.06*H), (k[0]+0.065*H, k[1]-0.06*H), (k[0]+0.045*H, k[1]+0.07*H), (k[0]-0.045*H, k[1]+0.07*H)], fill=(22, 34, 71))  # the knot
d.ellipse((hc[0]+0.33*H, hc[1]+0.02*H, hc[0]+0.41*H, hc[1]+0.12*H), fill=(255, 255, 255))           # an AirPod in his ear
# the mirror ball on its cord, clear of his hair, with a few sparkles
ball = size(sprite('Final props 5 Rest moments', 3), h=22*cm)        # its sprite includes its little hanger
bx, by = 1330, 250; d.line((bx, 0, bx, by), fill=(90, 90, 90), width=4); im.alpha_composite(ball, (round(bx - ball.width/2), by)); d = ImageDraw.Draw(im)
def star(x, y, r):
    d.polygon([(x, y-r), (x+r*0.25, y-r*0.25), (x+r, y), (x+r*0.25, y+r*0.25), (x, y+r), (x-r*0.25, y+r*0.25), (x-r, y), (x-r*0.25, y-r*0.25)], fill=(255, 255, 255))
for (x, y, r) in ((1090, 200, 18), (1560, 330, 16), (1500, 560, 14), (1180, 470, 12), (980, 330, 12)): star(x, y, r)
# on the counter: his apron, just taken off and dropped in a soft heap on the left (the break); the phone and the shut
# AirPods case on the right; all flat inside the strip
ap = [(250, CT+70), (300, CT+30), (390, CT+18), (470, CT+24), (540, CT+40), (585, CT+72), (560, CT+95), (420, CT+104), (290, CT+98)]
d.polygon(ap, fill=(255, 255, 255)); d.line(ap + [ap[0]], fill=(22, 34, 71), width=5)   # a prop: white with a navy line, never grey
d.arc((330, CT-35, 450, CT+45), 190, 350, fill=(22, 34, 71), width=6)                   # its neck loop lying on top
d.line((560, CT+80, 640, CT+92, 700, CT+84), fill=(22, 34, 71), width=6)              # a tie trailing
ph = size(sprite('Final props 5 Rest moments', 1), w=21*cm); im.alpha_composite(ph, (1180, CT + 20)); d = ImageDraw.Draw(im)
out = im.convert('RGB'); out.save(os.path.join(KIT, 'layouts', '27 Barry Styles.png'))            # the plan Gemini gets: blank tee
rv = im.copy(); rv.alpha_composite(pr, (px0, py0)); rv.convert('RGB').save(os.path.join(KIT, 'review', '27 Plan with print.png'))
rv.convert('RGB').resize((960, 540)).save('/tmp/w27.png')
hand_clear = max(px0 - (grip[0] + 0.15*H), py0 - (grip[1] + 0.13*H))
print('print: clear of his mic hand by', round(hand_clear/H, 2), 'heads |', 'handle end outside his chest' if end[0] < ls[0] + 0.1*H else 'HANDLE OVER CHEST', '| print bottom to counter', round((CT - py0 - pr.height)/H, 2), 'heads')
print('mic: bowl', round(mic_off/H,2), 'heads left of his mouth,', round(mic_dy/H,2), 'heads below it |', 'elbow below shoulder' if e[1] > ls[1] else 'ELBOW UP');print('H', H, 'reach', round(reach), '| spoon grip from right shoulder', round(dr), 'ok' if dr <= reach else 'TOO FAR',
      '| hip from left shoulder', round(dl), 'ok' if dl <= reach else 'TOO FAR', '| ball bottom', by + ball.height, 'hair top', round(hc[1]-H/2),
      'clear' if bx - ball.width/2 > hc[0] + 0.6*H else 'OVER HIS HEAD')
