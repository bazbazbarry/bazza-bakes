"""#27 take 7: the hip hand drawn by Claude as finished art, in the take's own line (navy 17,31,57, 7 px), because Gemini drew a
fist three takes running whatever the paste-up showed (Baz, 1 Jan: "properly redraw it").
The move (BRITs stills): the forearm comes down from the elbow out wide to the wrist at his waist; under the watch the wrist bends
sharply and the hand hangs straight down, the back of the hand pressed flat against the side of his hip, palm facing out, so from the
front it is side-on. The hand's inner edge IS his hip line. Its outer edge, the little-finger side, reads in order: the forearm's lower
edge carrying on past the strap, the bend, a slight dip at the wrist, the soft bulge of the heel of the palm, the little finger's knuckle,
a step in to the finger (fingers are thinner than the palm seen edge-on), a soft bump at its middle joint, and a rounded tip just above
the counter. Proportions from the rig (hand about half his head; Bazza's short, chunky fingers)."""
import sys
import numpy as np
from PIL import Image, ImageDraw
SRC = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/uploads/8bd55e5e-image.jpg'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/posekit/fixes/27 take 7 fixed.png'
NV = (17, 31, 57, 255); LW = 7; CT = 1251
a = np.array(Image.open(SRC).convert('RGB')); Hh, Ww = a.shape[:2]
hy = [1040, 1050, 1060, 1080, 1100, 1120, 1140, 1160, 1180, 1200, 1220, 1240, 1251, 1290]
hx = [1200, 1204, 1211, 1225, 1237, 1249, 1260, 1269, 1277, 1283, 1287, 1290, 1292, 1296]
def hip(y): return np.interp(y, hy, hx)                                              # his hip line, as take 7 drew it (measured)
outer = [(1341, 1037), (1337, 1050), (1330, 1062), (1322, 1072), (1306, 1087), (1293, 1100), (1285, 1112), (1289, 1124), (1299, 1137),
         (1309, 1151), (1316, 1164), (1320, 1174), (1317, 1182), (1310, 1188), (1308, 1200), (1311, 1213), (1312, 1226),
         (1309, 1237), (1303, 1244), (1294, 1247)]
tip_join = (hip(1246), 1246)
body = [(hip(y), y) for y in range(1246, 1035, -4)]
hand = outer + [tip_join] + body + [(1200, 1028), (1318, 1028)]               # closed over the wrist, under the watch
S = 4; X0, Y0 = 1180, 1020; PW, PH = 250, 240
m = Image.new('L', (PW*S, PH*S), 0); ImageDraw.Draw(m).polygon([((x - X0)*S, (y - Y0)*S) for x, y in hand], fill=255)
mask = np.array(m.resize((PW, PH), Image.LANCZOS)) > 127
yy, xx = np.mgrid[Y0:Y0 + PH, X0:X0 + PW]; reg = a[Y0:Y0 + PH, X0:X0 + PW].copy()
watch = (xx >= 1318) & (yy < 1040)                                                   # the watch, strap and forearm above it, untouched
zone = (xx > hip(yy) + 4.5) & (yy < CT) & (yy >= 1036) & ~watch
reg[zone & ~mask] = (0, 255, 0); reg[zone & mask] = (255, 255, 255); a[Y0:Y0 + PH, X0:X0 + PW] = reg
L = Image.new('RGBA', (PW*S, PH*S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
def q(p): return ((p[0] - X0)*S, (p[1] - Y0)*S)
pts = outer + [tip_join]
d.line([q(p) for p in pts], fill=NV, width=LW*S, joint='curve')
for p in pts: r = LW*S/2; d.ellipse((q(p)[0] - r, q(p)[1] - r, q(p)[0] + r, q(p)[1] + r), fill=NV)
L = L.resize((PW, PH), Image.LANCZOS); cut = np.array(L); cut[(CT - Y0):, :, 3] = 0
im = Image.fromarray(a).convert('RGBA'); im.alpha_composite(Image.fromarray(cut), (X0, Y0))
im.convert('RGB').save(OUT); print('saved', OUT)
