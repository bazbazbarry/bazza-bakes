"""#27 from take 10: his own head back on (Baz, 1 Jan: 'is the body shape now too Harry Styles... and any of the head elements').
Take 7's head (his approved face, the flat moustache and the brows from the approved base) cut out and set on take 10's neck, chin to
chin, at the same size; take 10's narrower, gaunter head cleared to green around it (the spoon and its hand untouched)."""
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
BASE, HEAD, OUT = sys.argv[1:4]
b = np.array(Image.open(BASE).convert('RGB')).astype(int); h = np.array(Image.open(HEAD).convert('RGB')).astype(int)
def green(a): return (a[..., 1] > a[..., 0] + 60) & (a[..., 1] > a[..., 2] + 60)
Hh, Ww = b.shape[:2]
# 1. take 7's head: everything of him inside a polygon round his hair, ears and jaw
hp = [(572, 330), (650, 285), (760, 270), (870, 272), (950, 315), (1008, 410), (1022, 520), (1010, 610), (950, 672), (875, 718),
      (820, 728), (760, 705), (700, 668), (640, 645), (625, 570), (580, 475)]
m = Image.new('L', (Ww, Hh), 0); ImageDraw.Draw(m).polygon(hp, fill=255); hm = (np.array(m) > 0) & ~green(h)
hm = nd.binary_fill_holes(hm)
# 2. clear take 10's head (not the spoon or its hand)
op = [(596, 200), (690, 150), (860, 145), (960, 200), (1005, 330), (1005, 445), (935, 520), (890, 575), (815, 618), (740, 600),
      (690, 540), (690, 480), (600, 470), (585, 340)]
m2 = Image.new('L', (Ww, Hh), 0); ImageDraw.Draw(m2).polygon(op, fill=255); om = np.array(m2) > 0
# 3. place (Baz, 1 Jan: 'his head is so far to the right... it wouldn't align with the neck'): take 7's head carries a 25 deg tilt
#    towards the spoon, which pinned chin to chin swings his jaw off the neck. The study's head is bowed, not tilted: turn it back
#    30 deg to take 10's angle (eye line about 5 deg down to our right), then set its chin on take 10's chin, over the neck.
ROT = float(sys.argv[4]) if len(sys.argv) > 4 else -30.0
C7 = (820, 708); T10 = (802, 600)
H2 = np.zeros((Hh, Ww, 4), np.uint8); H2[..., :3] = h; H2[..., 3] = hm*255
L = Image.fromarray(H2, 'RGBA').rotate(ROT, center=C7, resample=Image.BICUBIC)
al = np.array(L)[..., 3] > 127; ys, xs = np.where(al)
cx = float(np.median(xs[(ys > ys.min() + 60) & (ys < ys.min() + 260)]))               # the middle of his head, across the brow
dx = 766 - cx; dy = 605 - ys.max()                                                   # onto take 10's head centre; jaw on the neck
L = L.transform((Ww, Hh), Image.AFFINE, (1, 0, -dx, 0, 1, -dy), resample=Image.BICUBIC)
print('head placed: shift', round(dx), round(dy))
la = np.array(L); newm = la[..., 3] > 127
o = b.copy(); o[om & ~newm] = (0, 255, 0)
# below his new chin, keep take 10's neck and collar: only clear old-head pixels above the collar line
out = Image.fromarray(o.astype(np.uint8)).convert('RGBA'); out.alpha_composite(L)
o2 = np.array(out.convert('RGB')).astype(int); gr = green(o2)
lab, n = nd.label(gr); big = lab == lab[5, 5]                                        # the background, from the corner
hole = gr & ~big; hole[:450] = False; hole[700:] = False                             # enclosed green left under his jaw: his neck and collar
o2[hole] = 255
box = np.zeros_like(gr); box[570:625, 750:886] = True; o2[box & gr] = 255              # the sliver between his jaw and collar
Image.fromarray(o2.astype(np.uint8)).save(OUT); print('saved', OUT)
