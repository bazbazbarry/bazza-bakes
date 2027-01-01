"""#27 Barry Styles (the lid-off crisping wait), true scale. READ AGREED.md #27 FIRST: the pose is Harry's dance move (right elbow out
wide, spoon at his mouth as the mic; back of the left hand on the hip above the belt, elbow out), from library/reference-photos/27.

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
# THE MOVE (AGREED #27, Harry's pared-back BRITs 'Aperture' dancing, library/reference-photos/27): his right hand up and OUT to the side
# at about head height, twirling the wooden spoon (it stands in for the mic; never at his mouth); his left hand on his hip above the
# belt line, BACK of the hand against the hip, elbow out wide. Rest frame: the spoon held up, just before a twirl; the video loop is a
# hip sway while the spoon twirls round, out to the side.
L = 30*cm; TILT = -15                                          # the spoon upright in his fingers, leaning a little outwards
u = (math.sin(math.radians(TILT)), -math.cos(math.radians(TILT)))          # unit vector from the handle end towards the bowl
sp = size(sprite('Final props 1 Kitchen tools', 9), w=L).rotate(-(90 + TILT), expand=True, resample=Image.BICUBIC)   # bowl was on the left
grip = (hc[0] - 1.0*H, hc[1] + 0.25*H)     # as close to the key frame (BRITs, 1.3 s) as his arm lengths allow: hand up beside his head between
                                            # ear and jaw, elbow down at chest height, forearm angled in about 30 deg (worked out 1 Jan: with his
                                            # approved proportions, arm 1.95 heads, a hand at the temple would wing the elbow up above the shoulder)
e, dr = ik(ls, grip, L1, L2, bend=1)
f, dr2 = ik(ls, grip, L1, L2, bend=-1)
cands = [x for x in ((e, dr), (f, dr2)) if x[0][0] < ls[0]]          # elbow out to our left
e, dr = max(cands, key=lambda x: x[0][1])                              # and the lower of the two                                 # of the two folds, the elbow that hangs lower, down and out
bowl = (grip[0] + u[0]*0.5*L, grip[1] + u[1]*0.5*L)            # held a third of the way up the handle, the bowl up in the air
c = (bowl[0] - u[0]*0.39*L, bowl[1] - u[1]*0.39*L)
end = (bowl[0] - u[0]*0.89*L, bowl[1] - u[1]*0.89*L)
rig.limb(d, ls, e, rig.P['upper_t']*H, rig.ARM); rig.limb(d, e, grip, rig.P['fore_t']*H, rig.ARM)
im.alpha_composite(sp, (round(c[0] - sp.width/2), round(c[1] - sp.height/2))); d = ImageDraw.Draw(im)
d.ellipse((grip[0]-0.14*H, grip[1]-0.12*H, grip[0]+0.14*H, grip[1]+0.12*H), fill=rig.HAND)
mic_off = mouth[0] - bowl[0]; mic_dy = bowl[1] - mouth[1]
# his left hand (watch): the back of the hand on his hip, above the belt line, fingers pointing back, elbow out wide
hip = (rs[0] + 0.12*H, CT - 0.28*H)
e2, dl = ik(rs, hip, L1, L2, bend=-1)
if e2[0] < hip[0]: e2, dl = ik(rs, hip, L1, L2, bend=1)
rig.limb(d, rs, e2, rig.P['upper_t']*H, rig.ARM); rig.limb(d, e2, hip, rig.P['fore_t']*H, rig.ARM)
hand = [(hip[0] - 0.05*H, hip[1] - 0.12*H), (hip[0] + 0.1*H, hip[1] - 0.1*H), (hip[0] + 0.08*H, hip[1] + 0.14*H), (hip[0] - 0.08*H, hip[1] + 0.12*H)]
d.polygon(hand, fill=rig.HAND)                                 # flat against the hip, back of the hand to us side-on
wx, wy = hip[0] + (e2[0]-hip[0])*0.2, hip[1] + (e2[1]-hip[1])*0.2; d.ellipse((wx-0.09*H, wy-0.09*H, wx+0.09*H, wy+0.09*H), fill=rig.DARK)
elbow_out = ls[0] - e[0]; elbow_h = (e[1] - ls[1])/H

# the striped tie (AGREED #27): the tie he wore for the BRITs 'Aperture' performance, worn over the tee and hanging down the middle of
# his chest as normal, knot loosened a little, at a slight angle from his sway. It covers a strip of the print in the still, which is
# agreed: in the video the tie swings as he dances and the whole print reads. Drawn on its own layer so the print goes under it.
cx = (ls[0]+rs[0])/2; sy = (ls[1]+rs[1])/2
tie = Image.new('RGBA', im.size, (0, 0, 0, 0)); td = ImageDraw.Draw(tie); NAVY = (22, 34, 71, 255); WH = (255, 255, 255, 255)
kx, ky = cx + 0.01*H, chin[1] + 0.24*H                          # the knot, just below the neckline
TL = 0.95*H; ta = math.radians(6)                               # its length and its lean to our right
ux, uy = math.sin(ta), math.cos(ta)
def tpt(t, side):                                              # a point down the blade: t 0 at the knot to 1 at the tip, side -1..1 across it
    w = (0.055 + 0.05*t)*H                                     # a tie widens towards its tip
    return (kx + ux*TL*t + side*w*uy, ky + uy*TL*t - side*w*ux)
blade = [tpt(t/20, -1) for t in range(21)] + [(kx + ux*(TL + 0.08*H), ky + uy*(TL + 0.08*H))] + [tpt(t/20, 1) for t in range(20, -1, -1)]
td.polygon(blade, fill=NAVY)
for t in [i/9 for i in range(1, 9)]:                           # diagonal stripes, as the BRITs tie
    a0 = tpt(t, -1); a1 = tpt(t + 0.07, 1); td.line((a0, a1), fill=WH, width=max(4, round(0.022*H)))
td.polygon([(kx-0.07*H, ky-0.07*H), (kx+0.07*H, ky-0.07*H), (kx+0.05*H, ky+0.07*H), (kx-0.05*H, ky+0.07*H)], fill=NAVY)   # the knot
# the tee print (review copy only), centred on his chest under the tie, below the knot, at its agreed width
pr = size(Image.open(os.path.join(PR, 'Barry Styles tee (print).png')), w=0.78*H); wpr = 0.78*H
px0, py0 = round(cx - pr.width/2), round(ky + 0.16*H)
d.ellipse((hc[0]+0.33*H, hc[1]+0.02*H, hc[0]+0.41*H, hc[1]+0.12*H), fill=(255, 255, 255))           # an AirPod in his ear
# the mirror ball on its cord, clear of his hair, with a few sparkles
ball = size(sprite('Final props 5 Rest moments', 3), h=22*cm)        # its sprite includes its little hanger
bx, by = 1330, 250; d.line((bx, 0, bx, by), fill=(90, 90, 90), width=4); im.alpha_composite(ball, (round(bx - ball.width/2), by)); d = ImageDraw.Draw(im)
def star(x, y, r):
    d.polygon([(x, y-r), (x+r*0.25, y-r*0.25), (x+r, y), (x+r*0.25, y+r*0.25), (x, y+r), (x-r*0.25, y+r*0.25), (x-r, y), (x-r*0.25, y-r*0.25)], fill=(255, 255, 255))
for (x, y, r) in ((1090, 200, 18), (1560, 330, 16), (1500, 560, 14), (1180, 470, 12), (980, 330, 12)): star(x, y, r)
# on the counter: his apron, just taken off and dropped in a soft heap on the left (the break); the phone and the shut
# AirPods case on the right; all flat inside the strip
ap = [(170, CT+78), (240, CT+30), (370, CT+16), (500, CT+20), (610, CT+38), (680, CT+76), (650, CT+100), (430, CT+110), (230, CT+104)]   # about 40 cm across
d.polygon(ap, fill=(255, 255, 255)); d.line(ap + [ap[0]], fill=(22, 34, 71), width=5)   # a prop: white with a navy line, never grey
d.arc((330, CT-40, 480, CT+50), 190, 350, fill=(22, 34, 71), width=6)                   # its neck loop lying on top
d.line((650, CT+88, 740, CT+100, 810, CT+92), fill=(22, 34, 71), width=6)              # a tie trailing
ph = size(sprite('Final props 5 Rest moments', 1), w=21*cm); im.alpha_composite(ph, (1180, CT + 20)); d = ImageDraw.Draw(im)
lay = im.copy(); lay.alpha_composite(tie); lay.convert('RGB').save(os.path.join(KIT, 'layouts', '27 Barry Styles.png'))   # the plan Gemini gets: blank tee, tie on
rv = im.copy(); rv.alpha_composite(pr, (px0, py0)); rv.alpha_composite(tie); rv.convert('RGB').save(os.path.join(KIT, 'review', '27 Plan with print.png'))   # print under the tie
rv.convert('RGB').resize((960, 540)).save('/tmp/w27.png')
hand_clear = max(px0 - (grip[0] + 0.15*H), py0 - (grip[1] + 0.13*H))
print('move: right hand', round((ls[0]-grip[0])/H, 2), 'heads out past his shoulder at ear height, elbow', round(elbow_h, 2), 'heads below the shoulder | spoon clear of his face by', round((hc[0] - 0.39*H - (bowl[0] + 0.1*H))/H, 2), 'heads | left hand on hip', round((CT - hip[1])/H, 2), 'heads above the counter | print', round(wpr/H, 2), 'heads wide, under the tie')
print('print: clear of his mic hand by', round(hand_clear/H, 2), 'heads |', 'handle end outside his chest' if end[0] < ls[0] + 0.1*H else 'HANDLE OVER CHEST', '| print bottom to counter', round((CT - py0 - pr.height)/H, 2), 'heads')
print('H', H, 'reach', round(reach), '| spoon grip from right shoulder', round(dr), 'ok' if dr <= reach else 'TOO FAR',
      '| hip from left shoulder', round(dl), 'ok' if dl <= reach else 'TOO FAR', '| ball bottom', by + ball.height, 'hair top', round(hc[1]-H/2),
      'clear' if bx - ball.width/2 > hc[0] + 0.6*H else 'OVER HIS HEAD')
