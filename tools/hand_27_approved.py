"""#27 hip hand, built from an APPROVED drawing of his own hand (Baz, 1 Jan: my drawn fingers were 'weird floppy fingers' and
Gemini copied them). Source: his left hand, flat, fingers together, in 'Scoring with the UFO lame' (library/approved-scenes), cut
out at the wrist on its own white fill and outline. Turned about 87 deg so the fingers point down (and a little out, along his
hip), which puts the back of the hand against his hip and the little-finger side outward, as in Harry's move; scaled so the hand is
about half his head; its wrist set under take 7's watch. Then take 7's fist is cleared and the hand laid on."""
import math, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
TAKE = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/uploads/8bd55e5e-image.jpg'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/posekit/fixes/27 take 7 fixed.png'
SRC = '/home/claude/posekit/library/approved-scenes/Scoring with the UFO lame.png'
CT = 1251
# 1. cut the hand out of the approved still
s = np.array(Image.open(SRC).convert('RGB')).astype(int); Hs, Ws = s.shape[:2]
poly = [(1082, 1201), (1087, 1190), (1121, 1143), (1238, 1083), (1330, 1092), (1428, 1104),    # along the middle|ring line, then to the wrist
        (1428, 1214), (1330, 1224), (1262, 1238), (1218, 1250), (1175, 1246), (1130, 1226), (1098, 1222)]   # (Baz: only the ring and little fingers)
pm = Image.new('L', (Ws, Hs), 0); ImageDraw.Draw(pm).polygon(poly, fill=255); pm = np.array(pm) > 0
white = (s.min(2) > 200) & pm
lw_, nw_ = nd.label(white); white = lw_ == (1 + int(np.argmax(nd.sum(white, lw_, range(1, nw_ + 1)))))   # the hand's own white only
solid = nd.binary_fill_holes(nd.binary_closing(white, iterations=5)) & pm
hand = nd.binary_fill_holes(nd.binary_dilation(solid, iterations=6)) & pm            # its own outline, about 6 px, and its nails come with it
lab, n = nd.label(hand); hand = lab == (1 + int(np.argmax(nd.sum(hand, lab, range(1, n + 1)))))
src = np.zeros((Hs, Ws, 4), np.uint8); src[..., :3] = s; src[..., 3] = hand*255
# 2. the transform: wrist centre and middle fingertip to their places in take 7
Sw, St = np.array([1420., 1110.]), np.array([1065., 1190.])
Dw = np.array([1300., 1050.]); L = 175.; ang = math.radians(80)                     # fingers down and a touch outward, along his hip
Dt = Dw + L*np.array([math.cos(ang), math.sin(ang)])
sc = L/np.linalg.norm(St - Sw); phi = math.atan2(*(Dt - Dw)[::-1]) - math.atan2(*(St - Sw)[::-1])
c, sn = math.cos(-phi)/sc, math.sin(-phi)/sc                                         # inverse: source = Sw + R(-phi)(p - Dw)/sc
A = (c, -sn, Sw[0] - c*Dw[0] + sn*Dw[1], sn, c, Sw[1] - sn*Dw[0] - c*Dw[1])
def fwd(p): v = np.array(p, float) - Sw; cp, sp = math.cos(phi), math.sin(phi); return Dw + sc*np.array([cp*v[0] - sp*v[1], sp*v[0] + cp*v[1]])
hy = [1040, 1050, 1060, 1080, 1100, 1120, 1140, 1160, 1180, 1200, 1220, 1240, 1251, 1290]
hx = [1200, 1204, 1211, 1225, 1237, 1249, 1260, 1269, 1277, 1283, 1287, 1290, 1292, 1296]
ringline = [fwd(p) for p in ((1087, 1190), (1121, 1143), (1180, 1115))]
dx = float(np.mean([np.interp(q[1], hy, hx) - q[0] for q in ringline]))             # its edge onto the hip line's centre
Dw = Dw + np.array([dx, 0.]); A = (c, -sn, Sw[0] - c*Dw[0] + sn*Dw[1], sn, c, Sw[1] - sn*Dw[0] - c*Dw[1])
t = Image.open(TAKE).convert('RGB'); T = np.array(t).astype(int)
lay = Image.fromarray(src, 'RGBA').transform(t.size, Image.AFFINE, A, resample=Image.BICUBIC)
la = np.array(lay).astype(int)
al = la[..., 3] > 127; full = nd.binary_fill_holes(nd.binary_closing(al, iterations=3))   # close the nails the cut left open
la[full & ~al] = (255, 255, 255, 255)
# its lines were scaled to about 3 px: thicken them a little towards take 7's line, over white, so the hand sits in the same line as the rest
a0 = la[..., 3:4]/255.; onw = la[..., :3]*a0 + 255*(1 - a0)
fp = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)                              # a small round footprint: one pixel each side
thick = np.stack([nd.minimum_filter(onw[..., k], footprint=fp) for k in range(3)], -1)
m2 = nd.binary_dilation(la[..., 3] > 127, iterations=1)
la = np.dstack([thick, m2[..., None]*255]).clip(0, 255).astype(np.uint8); la[CT:, :, 3] = 0
# 3. clear take 7's fist right of his hip line; his wrist under the watch stays white
yy, xx = np.mgrid[0:T.shape[0], 0:T.shape[1]]; hip = np.interp(yy, hy, hx)
zone = (xx > hip + 4.5) & (xx < 1430) & (yy >= 1036) & (yy < CT) & ~((xx >= 1318) & (yy < 1040))
T[zone] = (0, 255, 0)
edge = (xx > hip - 3) & (xx < hip + 8) & (yy >= 1036) & (yy < CT)
T[..., 1] = np.where(edge, np.minimum(T[..., 1], np.maximum(T[..., 0], T[..., 2]) + 15), T[..., 1])
O = fwd((1428, 1205)); K = fwd((1238, 1086)); M = fwd((1330, 1160))                # wrist cut (little-finger side), ring knuckle, inside the palm
wrist = [(1200, 1036), (1338, 1036), (1341, 1042), tuple(O), tuple(M), tuple(K)] + [(np.interp(y, hy, hx), y) for y in range(int(K[1]), 1036, -4)]
wm = Image.new('L', t.size, 0); ImageDraw.Draw(wm).polygon(wrist, fill=255)
T[(np.array(wm) > 0) & (xx > hip + 4.5)] = 255
out = Image.fromarray(T.astype(np.uint8)).convert('RGBA'); out.alpha_composite(Image.fromarray(la))
# the forearm's outer edge carries on from the strap into the hand's little-finger side (drawn at 4x)
S4 = 4; Lc = Image.new('RGBA', (t.size[0]*S4, t.size[1]*S4), (0, 0, 0, 0)); dc = ImageDraw.Draw(Lc)
mid = ((1341 + O[0])/2 + 6, (1042 + O[1])/2)                                            # a soft bulge: the heel of the bent wrist
pts = [(1341, 1040), mid, tuple(O)]
dc.line([(x*S4, y*S4) for x, y in pts], fill=(17, 31, 57, 255), width=7*S4, joint='curve')
for x, y in pts: dc.ellipse(((x - 3.5)*S4, (y - 3.5)*S4, (x + 3.5)*S4, (y + 3.5)*S4), fill=(17, 31, 57, 255))
out.alpha_composite(Lc.resize(t.size, Image.LANCZOS))
print('slide', round(dx, 1), 'wrist cut', O.round(), 'knuckle', K.round())
out.convert('RGB').save(OUT); print('saved', OUT, 'scale', round(sc, 3), 'turn', round(math.degrees(phi), 1))
