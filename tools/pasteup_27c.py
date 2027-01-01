"""#27 paste-up C (RULES 17), from take 5, against the BRITs and tour stills (library/reference-photos/27):
  1. more energy: the whole figure leans a further 4 deg and his head tips a further 3 deg (tools/pasteup_27b.py; 10 and 8 in all)
  2. his left hand as in the stills: the wrist at his waist, bent sharply, and the hand hanging flat against his hip with the fingers
     pointing straight down, the back of the hand to us; the forearm rises from the wrist to the elbow out wide (take 5 had a fist)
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
d.line([(edge(1082), 1082), (edge(CT - 1), CT - 1)], fill=NAVY, width=LW)
# 2b. the hand, flat against his hip, fingers down, back of the hand to us (so his thumb is on our left, by his body); drawn at 4x
S = 4; X0, Y0 = 1212, 1060; Lh = Image.new('RGBA', (220*S, 230*S), (0, 0, 0, 0)); hd = ImageDraw.Draw(Lh)
def P_(x, y): return ((x - X0)*S, (y - Y0)*S)
NV = NAVY + (255,); WH = (255, 255, 255, 255); lw = LW*S
back = [P_(1278, 1080), P_(1372, 1088), P_(1380, 1130), P_(1376, 1168), P_(1250, 1168), P_(1250, 1120)]       # back of the hand, wrist to knuckles
fingers = [(1258, 1166, 1282), (1284, 1168, 1309), (1311, 1168, 1336), (1338, 1166, 1368)]                       # index to little finger, left to right
for (xl, yt, xr) in fingers:                                             # each finger a soft rounded bar running down past the counter
    hd.rounded_rectangle((*P_(xl, yt - 10), *P_(xr, CT + 24)), radius=12*S, fill=WH, outline=NV, width=int(lw*0.75))
hd.polygon(back, fill=WH); hd.line(back[:4], fill=NV, width=lw, joint='curve'); hd.line([back[5], back[0]], fill=NV, width=lw)
for (xl, yt, xr) in fingers: hd.arc((*P_(xl + 3, yt - 12), *P_(xr - 3, yt + 8)), 200, 340, fill=NV, width=int(lw*0.5))   # knuckle bumps
thumb = [P_(1254, 1112), P_(1232, 1140), P_(1228, 1176), P_(1244, 1186), P_(1256, 1150)]                              # thumb on our left, tucked against his hip
hd.polygon(thumb, fill=WH); hd.line(thumb + [thumb[0]], fill=NV, width=int(lw*0.8), joint='curve')
Lh = Lh.resize((Lh.width//S, Lh.height//S), Image.LANCZOS)
im = im.convert('RGBA'); cut = np.array(Lh); cut[(CT - Y0):, :, 3] = 0; im.alpha_composite(Image.fromarray(cut), (X0, Y0)); im = im.convert('RGB'); d = ImageDraw.Draw(im)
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
