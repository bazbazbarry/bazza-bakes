"""#27 brows, in pixels on the final take (Baz, 1 Jan: "they feel like two rectangles"). His brows as on the character sheet: thick,
low, mostly straight, a slight lift at the outer ends; rounded at the inner head and tapering a little to the tail. The groove face
tips both inner heads down towards his nose by the same amount (about 12 deg in the face's own frame, which is tilted about 25 deg,
right side up), with two short, light creases between them. Drawn at 4x in the take's line colour."""
import math, sys
import numpy as np
from PIL import Image, ImageDraw
SRC, OUT = sys.argv[1], sys.argv[2]
NV = (17, 31, 57, 255); C = (790, 492); th = math.radians(-25); cs, sn = math.cos(th), math.sin(th)
def W(lx, ly): return (C[0] + lx*cs - ly*sn, C[1] + lx*sn + ly*cs)
a = np.array(Image.open(SRC).convert('RGB')).astype(int); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
dx, dy = xx - C[0], yy - C[1]; LX = dx*cs + dy*sn; LY = -dx*sn + dy*cs
ink = (a.sum(2) < 700) & ~((a[..., 1] > a[..., 0] + 40) & (a[..., 1] > a[..., 2] + 40))
gx = [695, 710, 730, 750, 770, 790, 800, 810, 820, 830, 845, 860, 875, 890, 905]; gy = [543, 534.5, 524, 517, 514.5, 513.5, 510, 498, 486, 476, 468.5, 462, 457, 457, 452]
slope = np.abs(np.gradient(np.interp(np.arange(a.shape[1]), gx, gy)))[xx]
bar = (np.abs(yy - np.interp(xx, gx, gy)) < 4.5*np.sqrt(1 + slope**2)) & (xx >= 695) & (xx <= 905)          # the glasses' top line as take 7 drew it (measured): never erased
z = (LX > -118) & (LX < 102) & (LY > -42) & (LY < 2) & ink & ~bar; a[z] = 255                      # the old bars and creases (the glasses' bar sits below, at about +9)
im = Image.fromarray(a.astype(np.uint8)).convert('RGBA')
# the new brows are drawn in the glasses' frame (about 21 deg), the approved base flexed: a short, solid, gently arched lozenge, thickest
# just in from the inner end, rounded both ends; the groove pulls the inner end down towards the nose and pushes the arch's peak out.
th2 = math.radians(-21); c2, s2 = math.cos(th2), math.sin(th2); C2 = (790, 494)
def W(lx, ly): return (C2[0] + lx*c2 - ly*s2, C2[1] + lx*s2 + ly*c2)
S = 4; L = Image.new('RGBA', (im.width*S, im.height*S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
def brow(sgn, dy):
    P0, P1, P2 = (22*sgn, -5 + dy), (66*sgn, -25 + dy), (95*sgn, -14 + dy)            # inner end pulled down, peak out towards the tail
    top, bot = [], []
    for i in range(61):
        t = i/60; x = (1-t)**2*P0[0] + 2*(1-t)*t*P1[0] + t*t*P2[0]; y = (1-t)**2*P0[1] + 2*(1-t)*t*P1[1] + t*t*P2[1]
        tx = 2*(1-t)*(P1[0]-P0[0]) + 2*t*(P2[0]-P1[0]); ty = 2*(1-t)*(P1[1]-P0[1]) + 2*t*(P2[1]-P1[1]); n = math.hypot(tx, ty)
        w = ((13*(1 - t) + 8*t) + 13*math.sin(math.pi*min(1, t*1.15))**1.1)/2           # about 13 at the inner end, 25 near it, 8 at the tail: as fat as the approved brows
        nx, ny = -ty/n*w, tx/n*w; top.append((x + nx, y + ny)); bot.append((x - nx, y - ny))
    d.polygon([(W(*p)[0]*S, W(*p)[1]*S) for p in top + bot[::-1]], fill=NV)
    for (p, r) in ((P0, 6.5), (P2, 4)):
        cx, cy = W(*p); d.ellipse(((cx - r)*S, (cy - r)*S, (cx + r)*S, (cy + r)*S), fill=NV)
brow(-1, 0); brow(1, -12)
d.line([(x*S, y*S) for x, y in [(712, 533), (730, 524), (750, 514.5), (770, 505), (790, 496), (810, 486), (830, 476), (845, 468.5)]], fill=NV, width=int(4.5*S), joint='curve')   # the glasses' straight top bar, healed where the old brows sat on it                                                                  # the far brow sits as far above its lens as the near one
for sgn in (-1, 1):                                                                     # two short, light creases between them
    pts = [W(6*sgn, -4), W(7.5*sgn, -12), W(7*sgn, -19)]
    d.line([(x*S, y*S) for x, y in pts], fill=NV, width=int(3.5*S), joint='curve')
im.alpha_composite(L.resize(im.size, Image.LANCZOS)); im.convert('RGB').save(OUT); print('saved', OUT)
