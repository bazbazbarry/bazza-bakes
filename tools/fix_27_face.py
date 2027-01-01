"""#27 face guide, in pixels on take 6 (before the lean): the groove face from the BRITs stills, in the face's own frame (tilted about
16 deg, right side up). Brows low and pinched down towards the nose (Gemini drew them raised in the middle: worried); the worry creases
and forehead line out; the moustache as the character head (a flat, even band with square ends, a gentle chevron), not Gemini's droop;
the mouth a small closed pout under it, no smile lines."""
import math, sys
import numpy as np
from PIL import Image, ImageDraw
SRC, OUT = sys.argv[1], sys.argv[2]
NV = (17, 31, 57, 255); C = (943, 490); th = math.radians(-16); cs, sn = math.cos(th), math.sin(th)
def W(lx, ly): return (C[0] + lx*cs - ly*sn, C[1] + lx*sn + ly*cs)
im = Image.open(SRC).convert('RGB'); a = np.array(im).astype(int)
yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; dx, dy = xx - C[0], yy - C[1]
LX = dx*cs + dy*sn; LY = -dx*sn + dy*cs
navy = (a.sum(2) < 748) & ~((a[..., 1] > a[..., 0] + 40) & (a[..., 1] > a[..., 2] + 40));   # lines and their soft edges, not the green
wh = np.array((255, 255, 255))
def clear(x0, x1, y0, y1): z = (LX > x0) & (LX < x1) & (LY > y0) & (LY < y1) & navy; a[z] = wh
clear(-110, 115, -70, -39.5)          # the brows (above the glasses' top bar) and the worry creases between them
clear(-95, 35, -100, -78)             # the forehead line
clear(-80, 78, 52, 140)               # the moustache, the wavy mouth, the smile lines
im = Image.fromarray(a.astype(np.uint8)).convert('RGBA')
S = 4; L = Image.new('RGBA', (im.width*S, im.height*S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
def P(pts): return [(W(x, y)[0]*S, W(x, y)[1]*S) for x, y in pts]
def band(p0, p1, t):                  # a brow: an even band with softly squared ends
    (x0, y0), (x1, y1) = p0, p1; L_ = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0)/L_*t/2, (x1 - x0)/L_*t/2
    return [(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)]
for p0, p1 in (((-96, -62), (-28, -32)), ((28, -32), (96, -62))):          # pinched down towards the nose (about 24 deg each way against the tilt of his head)
    d.polygon(P(band(p0, p1, 14)), fill=NV)
    for q in (p0, p1):
        r = 7*S; cx, cy = W(*q); d.ellipse((cx*S - r, cy*S - r, cx*S + r, cy*S + r), fill=NV)
# the moustache, as the character head: centred under the nose, a gentle chevron, square ends
m = [(-68, 80), (-45, 70), (-22, 64), (-5, 62), (12, 64), (35, 70), (58, 80), (58, 98), (38, 93), (18, 90), (3, 88), (-5, 84), (-13, 88), (-28, 90), (-48, 93), (-68, 98)]
d.polygon(P(m), fill=NV)
# the pout: lips pushed forward, closed
d.line(P([(-16, 104), (-9, 102), (-3, 103), (3, 102), (8, 104)]), fill=NV, width=int(4.5*S), joint='curve')
d.arc([*(W(-19, 96)), *(W(11, 120))] and [min(W(-19, 96)[0], W(11, 120)[0])*S, min(W(-19, 96)[1], W(11, 120)[1])*S,
       max(W(-19, 96)[0], W(11, 120)[0])*S, max(W(-19, 96)[1], W(11, 120)[1])*S], 20, 160, fill=NV, width=int(4.5*S))
L = L.resize(im.size, Image.LANCZOS); im.alpha_composite(L); im.convert('RGB').save(OUT); print('saved', OUT)
