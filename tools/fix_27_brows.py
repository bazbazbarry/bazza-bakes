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
gx = [695, 710, 730, 750, 770, 790, 810, 830, 850, 880, 905]; gy = [543, 534.5, 524, 517, 514.5, 513.5, 509, 502, 496.5, 485, 476]
bar = (np.abs(yy - np.interp(xx, gx, gy)) < 4.5) & (xx >= 695) & (xx <= 905)          # the glasses' top line as take 7 drew it (measured): never erased
z = (LX > -118) & (LX < 102) & (LY > -42) & (LY < 2) & ink & ~bar; a[z] = 255                      # the old bars and creases (the glasses' bar sits below, at about +9)
im = Image.fromarray(a.astype(np.uint8)).convert('RGBA')
S = 4; L = Image.new('RGBA', (im.width*S, im.height*S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
def brow(sgn):
    P0, P1, P2 = (20*sgn, -7), (56*sgn, -22), (96*sgn, -19)                         # inner head dipped, a soft arch, the tail lifting a touch                         # inner head, middle, outer tail (slight lift)
    top, bot = [], []
    for i in range(41):
        t = i/40; x = (1-t)**2*P0[0] + 2*(1-t)*t*P1[0] + t*t*P2[0]; y = (1-t)**2*P0[1] + 2*(1-t)*t*P1[1] + t*t*P2[1]
        tx = 2*(1-t)*(P1[0]-P0[0]) + 2*t*(P2[0]-P1[0]); ty = 2*(1-t)*(P1[1]-P0[1]) + 2*t*(P2[1]-P1[1]); n = math.hypot(tx, ty)
        w = (15 - 2*t - 5*t**3)/2                                                      # 15 px at the head, about 8 at the tail
        nx, ny = -ty/n*w, tx/n*w; top.append((x + nx, y + ny)); bot.append((x - nx, y - ny))
    pts = top + bot[::-1]
    d.polygon([(W(*p)[0]*S, W(*p)[1]*S) for p in pts], fill=NV)
    for (p, r) in ((P0, 7.5), (P2, 4)):                                                 # a rounded head, a soft tail
        cx, cy = W(*p); d.ellipse(((cx - r)*S, (cy - r)*S, (cx + r)*S, (cy + r)*S), fill=NV)
brow(-1); brow(1)
for sgn in (-1, 1):                                                                     # two short, light creases between them
    d.line([(W(5*sgn, -8)[0]*S, W(5*sgn, -8)[1]*S), (W(6.5*sgn, -15)[0]*S, W(6.5*sgn, -15)[1]*S), (W(6*sgn, -21)[0]*S, W(6*sgn, -21)[1]*S)],
           fill=NV, width=int(3.5*S), joint='curve')
im.alpha_composite(L.resize(im.size, Image.LANCZOS)); im.convert('RGB').save(OUT); print('saved', OUT)
