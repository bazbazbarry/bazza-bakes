"""#27 paste-up C (RULES 17), from take 5, against the BRITs and tour stills (library/reference-photos/27):
  1. more energy: the whole figure leans a further 4 deg and his head tips a further 3 deg (tools/pasteup_27b.py; 10 and 8 in all)
  2. his left hand as in the stills: the wrist at his waist, bent sharply, and the hand pressed flat against his hip, back of the hand to
     the hip, palm facing out, fingers straight down, so from the front only the little-finger edge shows; the forearm rises from the wrist to the elbow out wide (take 5 had a fist)
  3. an AirPod in each ear
  4. the phone (a music player mid-song) and the AirPods case: Claude's props (tools/props_27.py) in place of Gemini's"""
import subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude/posekit/tools'); import props_27 as P
SRC = '/mnt/user-data/uploads/27c39025-image.jpg'; OUT = '/home/claude/posekit/pasteups/27 hand paste-up.png'
NAVY = (22, 30, 60); LW = 8
subprocess.run(['python3', '/home/claude/posekit/tools/pasteup_27b.py', SRC, '4', '3', '/tmp/t5_lean.png'], check=True)
im = Image.open('/tmp/t5_lean.png').convert('RGB'); a = np.array(im); Hh, Ww = a.shape[:2]
CT = 1251
edge = lambda y: 1238 + (y - 1060) * 0.105                                  # his side's edge line (our right), as drawn in take 5
# 2a. out with the fist: white on his body, green beside it
yy, xx = np.mgrid[0:Hh, 0:Ww]
fist = (yy >= 1082) & (yy < CT) & (xx >= 1236) & (xx <= 1420)
fist &= ~((yy < 1100) & (xx > 1340) & (xx < 1400))                         # keep the bottom of the watch strap
b = a.copy(); b[fist & (xx > edge(yy) + 5)] = (0, 255, 0); b[fist & (xx <= edge(yy) + 5)] = (255, 255, 255)
im = Image.fromarray(b); d = ImageDraw.Draw(im)
d.line([(edge(1082), 1082), (edge(1096), 1096), (1250, 1100)], fill=NAVY, width=LW, joint='curve')      # his side down to the waist; below it the hand is his outline
# 2b. the hand as in the stills (Baz, 1 Jan): the back of the hand pressed flat against the side of his hip, the palm facing out away
#     from his body and the fingers pointing straight down, so from the front it is side-on: only the little-finger edge shows.
#     Drawn at 4x. The wrist bends sharply under the watch; the heel of the bend sweeps in from the forearm's outer edge.
S = 4; X0, Y0 = 1212, 1060; Lh = Image.new('RGBA', (220*S, 230*S), (0, 0, 0, 0)); hd = ImageDraw.Draw(Lh)
def P_(x, y): return ((x - X0)*S, (y - Y0)*S)
NV = NAVY + (255,); WH = (255, 255, 255, 255); GR = (0, 255, 0, 255); lw = LW*S
inner = [(1248, 1094), (1262, 1130), (1276, 1175), (1286, 1215), (1293, CT + 20)]          # against his hip (and now his outline)
outer = [(1400, 1086), (1380, 1104), (1352, 1124), (1338, 1150), (1337, 1172), (1333, 1200), (1330, CT + 20)]   # heel of the bent wrist, then the little-finger edge
hip = [(edge(1082) - 4, 1082), (1230, CT + 20)]
hd.polygon([P_(*q) for q in [hip[0]] + inner + [hip[1]]], fill=WH)                        # his hip, filled out to the hand
hd.polygon([P_(*q) for q in inner + outer[::-1]], fill=WH)
hd.line([P_(*q) for q in inner], fill=NV, width=lw, joint='curve')
hd.line([P_(*q) for q in outer], fill=NV, width=lw, joint='curve')
hd.line([P_(1322, 1196), P_(1318, CT + 20)], fill=NV, width=int(lw*0.6))                    # the little finger, seen along its side
Lh = Lh.resize((Lh.width//S, Lh.height//S), Image.LANCZOS)
c0 = np.array(im); c0[1096:CT, 1236:1420] = np.where((xx[1096:CT, 1236:1420] > edge(yy[1096:CT, 1236:1420]) + 5)[..., None], (0, 255, 0), c0[1096:CT, 1236:1420])
im = Image.fromarray(c0).convert('RGBA'); cut = np.array(Lh); cut[(CT - Y0):, :, 3] = 0; im.alpha_composite(Image.fromarray(cut), (X0, Y0)); im = im.convert('RGB')
c1 = np.array(im).astype(int); seam = (yy < 1094 - (xx - 1248)*8/152 + 3) & (yy > 1074) & (xx > 1238) & (xx < 1398)
c1[seam & (c1[..., 1] > c1[..., 0] + 25) & (c1[..., 1] > c1[..., 2] + 25)] = 255; im = Image.fromarray(c1.astype(np.uint8)); d = ImageDraw.Draw(im)   # close the seam under the forearm
# 2c. close the slivers of green between the hand, the wrist and his side (white, for Gemini to tidy)
from scipy import ndimage as nd
o = np.array(im).astype(int); g = (o[..., 1] > 170) & (o[..., 0] < 120) & (o[..., 2] < 120)
zone = np.zeros(g.shape, bool); zone[1040:CT, 1195:1420] = True
fill = nd.binary_fill_holes(nd.binary_closing(~g & zone, iterations=9)) & zone
o[fill & g] = (255, 255, 255); im = Image.fromarray(o.astype(np.uint8)); d = ImageDraw.Draw(im)
# 3. an AirPod in each ear: a little white bud with its stem
for (ex, ey) in ((806, 560), (1090, 498)):
    d.ellipse((ex - 14, ey - 12, ex + 14, ey + 12), fill=(255, 255, 255), outline=NAVY, width=5)
    d.rounded_rectangle((ex - 6, ey + 6, ex + 6, ey + 46), radius=6, fill=(255, 255, 255), outline=NAVY, width=5)
# 4. the phone and the case, Claude's props, wholly on the counter
c = np.array(im); c[CT + 6:, 1520:2050] = (255, 0, 255); im = Image.fromarray(c).convert('RGBA')
ph = P.phone_on_counter(236); cs = P.airpods_case(110)             # sized to lie wholly inside the counter strip
im.alpha_composite(ph, (1620, Hh - ph.height - 8)); im.alpha_composite(cs, (1880, Hh - cs.height - 34))
im.convert('RGB').save(OUT); print('phone', ph.size, 'top at', Hh - ph.height - 8, '(counter', CT, ')')
