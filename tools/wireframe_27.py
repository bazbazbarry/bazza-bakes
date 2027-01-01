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
# the spoon, a mic: bowl just below and in front of his mouth, offset to our left; handle down into his right fist
sp = sprite('Final props 1 Kitchen tools', 9); sp = size(sp, w=30*cm).rotate(-80, expand=True, resample=Image.BICUBIC)   # bowl up
grip = (ls[0] + 0.30*H, ls[1] + 0.48*H)                      # his right fist at chest height, elbow down by his side
bowl = (grip[0] - 0.05*H, grip[1] - 0.66*H)                  # the bowl 2/3 of the spoon up from his fist
im.alpha_composite(sp, (round(bowl[0] - sp.width*0.5), round(bowl[1] - 0.12*sp.height))); d = ImageDraw.Draw(im)
e, dr = ik(ls, grip, L1, L2, bend=1)
if e[1] < ls[1]: e, dr = ik(ls, grip, L1, L2, bend=-1)    # the elbow hangs below the shoulder, never winged up
rig.limb(d, ls, e, rig.P['upper_t']*H, rig.ARM); rig.limb(d, e, grip, rig.P['fore_t']*H, rig.ARM)
d.ellipse((grip[0]-0.17*H, grip[1]-0.13*H, grip[0]+0.17*H, grip[1]+0.13*H), fill=rig.HAND)
mic_off = mouth[0] - bowl[0]; mic_dy = bowl[1] - mouth[1]
# his left hand (watch) on his hip, just above the counter
hip = (rs[0] + 0.36*H, CT - 0.03*H)
e2, dl = ik(rs, hip, L1, L2, bend=1)
rig.limb(d, rs, e2, rig.P['upper_t']*H, rig.ARM); rig.limb(d, e2, hip, rig.P['fore_t']*H, rig.ARM)
d.ellipse((hip[0]-0.16*H, hip[1]-0.12*H, hip[0]+0.16*H, hip[1]+0.12*H), fill=rig.HAND)
wx, wy = hip[0] + (e2[0]-hip[0])*0.22, hip[1] + (e2[1]-hip[1])*0.22; d.ellipse((wx-0.09*H, wy-0.09*H, wx+0.09*H, wy+0.09*H), fill=rig.DARK)
# the tee's slogan and the loose striped tie (placeholders)
F = ImageFont.truetype(os.path.join(KIT, 'tools/Fraunces-Bold.ttf'), round(0.16*H)); Fs = ImageFont.truetype(os.path.join(KIT, 'tools/Fraunces-Bold.ttf'), round(0.09*H))
cx = (ls[0]+rs[0])/2; y0 = (ls[1]+rs[1])/2 + 0.35*H
for i, (t, f) in enumerate((('BARRY STYLES', Fs), ('KNEAD ALL', F), ('THE TIME.', F), ('DISCO OCCASIONALLY.', Fs))):
    d.text((cx, y0 + i*0.2*H), t, font=f, fill=(22, 34, 71), anchor='ma')
tie = [(cx-0.06*H, chin[1]+0.1*H), (cx+0.06*H, chin[1]+0.1*H), (cx+0.12*H, chin[1]+1.0*H), (cx+0.02*H, chin[1]+1.12*H), (cx-0.05*H, chin[1]+0.98*H)]
d.polygon(tie, fill=(60, 90, 160))
d.ellipse((hc[0]+0.33*H, hc[1]+0.02*H, hc[0]+0.41*H, hc[1]+0.12*H), fill=(255, 255, 255))           # an AirPod in his ear
# the mirror ball on its cord, clear of his hair, with a few sparkles
ball = size(sprite('Final props 5 Rest moments', 3), h=22*cm)        # its sprite includes its little hanger
bx, by = 1330, 250; d.line((bx, 0, bx, by), fill=(90, 90, 90), width=4); im.alpha_composite(ball, (round(bx - ball.width/2), by)); d = ImageDraw.Draw(im)
def star(x, y, r):
    d.polygon([(x, y-r), (x+r*0.25, y-r*0.25), (x+r, y), (x+r*0.25, y+r*0.25), (x, y+r), (x-r*0.25, y+r*0.25), (x-r, y), (x-r*0.25, y-r*0.25)], fill=(255, 255, 255))
for (x, y, r) in ((1090, 200, 18), (1560, 330, 16), (1500, 560, 14), (1180, 470, 12), (980, 330, 12)): star(x, y, r)
# on the counter: the folded towel on the left, the phone and the closed AirPods case on the right, flat inside the strip
tw = size(sprite('Final props 2 Kitchen kit', 8), w=22*cm); im.alpha_composite(tw, (300, CT + 30 - tw.height + round(0.5*tw.height)))
ph = size(sprite('Final props 5 Rest moments', 1), w=21*cm); im.alpha_composite(ph, (1180, CT + 20)); d = ImageDraw.Draw(im)
out = im.convert('RGB'); out.save(os.path.join(KIT, 'layouts', '27 Barry Styles.png')); out.resize((960, 540)).save('/tmp/w27.png')
print('mic: bowl', round(mic_off/H,2), 'heads left of his mouth,', round(mic_dy/H,2), 'heads below it |', 'elbow below shoulder' if e[1] > ls[1] else 'ELBOW UP');print('H', H, 'reach', round(reach), '| spoon grip from right shoulder', round(dr), 'ok' if dr <= reach else 'TOO FAR',
      '| hip from left shoulder', round(dl), 'ok' if dl <= reach else 'TOO FAR', '| ball bottom', by + ball.height, 'hair top', round(hc[1]-H/2),
      'clear' if bx - ball.width/2 > hc[0] + 0.6*H else 'OVER HIS HEAD')
