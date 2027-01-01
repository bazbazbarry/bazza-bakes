"""#27 take 7: the hip hand drawn by Claude on Gemini's take, in its own line (navy 17,31,57, 7 px), modelled on Harry's hand in the
BRITs stills (library/reference-photos/27): the forearm comes down from the elbow out wide to the wrist at his waist; under the watch
the wrist bends sharply and the hand hangs down over the side of his hip, the back of the hand pressed to the hip, palm facing out.
From the front we see the little-finger side, and the four fingers fan a little as they point down, so each reads as its own finger,
with small gaps at the tips: the little finger in front on the outer edge, then the ring, middle and index fingers behind it, tucked
against his hip. Bazza's hand (rig: about half his head, short chunky fingers). The hand sits over his hip line, as a hand would."""
import math, sys
import numpy as np
from PIL import Image, ImageDraw
SRC = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/uploads/8bd55e5e-image.jpg'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/posekit/fixes/27 take 7 fixed.png'
NV = (17, 31, 57, 255); WH = (255, 255, 255, 255); LW = 7; CT = 1251
a = np.array(Image.open(SRC).convert('RGB')); Hh, Ww = a.shape[:2]
hy = [1040, 1050, 1060, 1080, 1100, 1120, 1140, 1160, 1180, 1200, 1220, 1240, 1251, 1290]
hx = [1200, 1204, 1211, 1225, 1237, 1249, 1260, 1269, 1277, 1283, 1287, 1290, 1292, 1296]
def hip(y): return np.interp(y, hy, hx)                                              # his hip line, as take 7 drew it (measured)
X0, Y0, PW, PH, S = 1180, 1020, 250, 240, 4
yy, xx = np.mgrid[Y0:Y0 + PH, X0:X0 + PW]; reg = a[Y0:Y0 + PH, X0:X0 + PW].astype(int)
# 1. out with Gemini's fist: green right of his hip line, the watch and forearm above the strap untouched; untint the line's soft edge
watch = (xx >= 1318) & (yy < 1040)
zone = (xx > hip(yy) + 4.5) & (yy < CT) & (yy >= 1036) & ~watch
reg[zone] = (0, 255, 0)
edge = (xx > hip(yy) - 3) & (xx < hip(yy) + 8) & (yy < CT) & (yy >= 1036)
reg[..., 1] = np.where(edge, np.minimum(reg[..., 1], np.maximum(reg[..., 0], reg[..., 2]) + 15), reg[..., 1])
wrist_fill = [(1200, 1036), (1338, 1036), (1338, 1046), (1290, 1100), (hip(1100), 1100)]     # under the watch, his wrist is white
m = Image.new('L', (PW, PH), 0); ImageDraw.Draw(m).polygon([(x - X0, y - Y0) for x, y in wrist_fill], fill=255)
reg[(np.array(m) > 0) & (xx > hip(yy) + 4.5)] = (255, 255, 255)
a[Y0:Y0 + PH, X0:X0 + PW] = reg.astype(np.uint8)
# 2. the hand, at 4x
L = Image.new('RGBA', (PW*S, PH*S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
def q(p): return ((p[0] - X0)*S, (p[1] - Y0)*S)
def dot(p, r, c): cx, cy = q(p); d.ellipse((cx - r*S, cy - r*S, cx + r*S, cy + r*S), fill=c)
def finger(base, ang, length, w):                                                      # a chunky finger: outline, then fill; rounded tip
    tip = (base[0] + math.sin(math.radians(ang))*length, base[1] + math.cos(math.radians(ang))*length)
    d.line([q(base), q(tip)], fill=NV, width=int((w + 2*LW)*S)); dot(tip, w/2 + LW, NV)
    d.line([q(base), q(tip)], fill=WH, width=int(w*S)); dot(tip, w/2, WH)
    return tip
# back to front: index (tucked against the hip), middle (longest), ring, little (in front, on the outer edge, fanned out most)
for base, ang, length in (((1272, 1151), -6, 56), ((1288, 1153), 0, 64), ((1303, 1153), 8, 58), ((1318, 1151), 16, 48)):
    finger(base, ang, length, 10)                                                       # 16 px apart: each keeps its own white and line
# the back of the hand and the wrist over the finger roots: white, with its outline only along the little-finger side
palm_out = [(1341, 1037), (1337, 1050), (1330, 1062), (1320, 1073), (1306, 1086), (1297, 1098),   # the forearm's edge, then the bend
            (1300, 1110), (1310, 1123), (1319, 1136), (1325, 1147), (1326, 1153)]               # the heel of the palm to the little finger
palm_in = [(hip(y) + 4, y) for y in range(1150, 1035, -5)]
poly = palm_out + [(1318, 1157), (1303, 1159), (1288, 1159), (1272, 1157), (hip(1150) + 4, 1153)] + palm_in
d.polygon([q(p) for p in poly], fill=WH)
d.line([q(p) for p in palm_out], fill=NV, width=LW*S, joint='curve')
for p in palm_out: dot(p, LW/2, NV)
L = L.resize((PW, PH), Image.LANCZOS); cut = np.array(L); cut[(CT - Y0):, :, 3] = 0
im = Image.fromarray(a).convert('RGBA'); im.alpha_composite(Image.fromarray(cut), (X0, Y0))
im.convert('RGB').save(OUT); print('saved', OUT)
