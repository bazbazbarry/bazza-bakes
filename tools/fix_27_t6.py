"""#27 take 6 fix, in pixels on Gemini's take (Baz 1 Jan: Gemini drew a fist with a straight wrist; the AirPods case was upright
while the phone lies flat). Drawn in the take's own line (navy 17,31,57, 7 px) at 4x:
  1. the hip hand as in the BRITs stills: the wrist bends sharply under the watch, the back of the hand pressed flat against the side
     of his hip (his hip line is the hand's inner edge), palm facing out, fingers straight down behind the counter, so from the front
     it is side-on and only its little-finger edge shows
  2. the AirPods case lying flat on the counter in the same view as the phone (turned and squashed like it), with its thickness"""
import sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude/posekit/tools'); import props_27 as P
SRC = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/uploads/3dca2b24-image.jpg'
OUT = '/home/claude/posekit/fixes/27 take 6 fixed.png'
NV = (17, 31, 57, 255); WH = (255, 255, 255, 255); LW = 7; CT = 1251
im = Image.open(SRC).convert('RGB'); a = np.array(im); Hh, Ww = a.shape[:2]
def hip(y): return np.interp(y, [1062, 1120, 1160, 1200, 1251, 1290], [1241, 1257, 1271, 1282, 1290, 1294])   # centre of his hip line
# the new hand's outline: from under the watch strap, the heel of the bent wrist sweeps in, then the little-finger edge runs down
heel = [(1375, 1098), (1353, 1111), (1332, 1125), (1319, 1143)]                  # from the strap's lower corner, in and down
edge = [(1321, 1163), (1326, 1181), (1325, 1204), (1327, 1228), (1330, CT + 30)]
outline = heel + edge
body = [(hip(y), y) for y in range(CT + 30, 1061, -6)]
hand = [(1250, 1062), (1338, 1064), (1338, 1100)] + outline + body
# 1. out with the fist: green outside the new hand, white inside it, keeping his hip line and the watch strap
S = 4; X0, Y0 = 1200, 1040; PW, PH = 260, 260
mask = Image.new('L', (PW*S, PH*S), 0); ImageDraw.Draw(mask).polygon([((x - X0)*S, (y - Y0)*S) for x, y in hand], fill=255)
mask = np.array(mask.resize((PW, PH), Image.LANCZOS)) > 127
yy, xx = np.mgrid[Y0:Y0 + PH, X0:X0 + PW]
reg = a[Y0:Y0 + PH, X0:X0 + PW].copy()
strap = (xx >= 1338) & (yy < 1101)                                               # the watch, strap and forearm edge, untouched
keep_hip = np.abs(xx - hip(yy)) <= 4.5
forearm = yy < 1064 + (xx - 1245) * 0.02                                         # everything above the wrist stays as drawn
zone = (xx > hip(yy) + 4.5) & (xx < 1425) & (yy < CT) & ~forearm & ~strap
reg[zone & ~mask] = (0, 255, 0); reg[zone & mask] = (255, 255, 255)
a[Y0:Y0 + PH, X0:X0 + PW] = reg
# 2. the new lines, at 4x
L = Image.new('RGBA', (PW*S, PH*S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
def q(p): return ((p[0] - X0)*S, (p[1] - Y0)*S)
d.line([q(p) for p in outline], fill=NV, width=LW*S, joint='curve')
for p in outline[1:-1]: r = LW*S/2; d.ellipse((q(p)[0] - r, q(p)[1] - r, q(p)[0] + r, q(p)[1] + r), fill=NV)
d.line([q((1318, 1214)), q((1320, 1235)), q((1321, CT + 30))], fill=NV, width=int(LW*S*0.55), joint='curve')   # the little finger, seen along its side
L = L.resize((PW, PH), Image.LANCZOS); cut = np.array(L); cut[(CT - Y0):, :, 3] = 0
im = Image.fromarray(a).convert('RGBA'); im.alpha_composite(Image.fromarray(cut), (X0, Y0))
# 3. the AirPods case, lying flat like the phone
c = np.array(im); box = (1870, 1315, 2000, 1420)
c[box[1]:box[3], box[0]:box[2], :3] = (255, 0, 255); im = Image.fromarray(c)
cs = P.airpods_case_flat(118); im.alpha_composite(cs, (1872, 1398 - cs.height))
im.convert('RGB').save(OUT); print('saved', OUT, 'case', cs.size)
