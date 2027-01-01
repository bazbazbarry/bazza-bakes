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
hp = [(572, 330), (650, 285), (760, 270), (870, 272), (945, 320), (990, 420), (1000, 520), (992, 605), (945, 668), (875, 718),
      (820, 728), (760, 705), (700, 668), (640, 645), (625, 570), (580, 475)]
m = Image.new('L', (Ww, Hh), 0); ImageDraw.Draw(m).polygon(hp, fill=255); hm = (np.array(m) > 0) & ~green(h)
hm = nd.binary_fill_holes(hm)
# 2. clear take 10's head (not the spoon or its hand)
op = [(596, 200), (690, 150), (860, 145), (960, 200), (1005, 330), (1005, 445), (935, 520), (890, 575), (815, 618), (740, 600),
      (690, 540), (690, 480), (600, 470), (585, 340)]
m2 = Image.new('L', (Ww, Hh), 0); ImageDraw.Draw(m2).polygon(op, fill=255); om = np.array(m2) > 0
# 3. place: take 7's chin (820, 708) onto take 10's chin (805, 612)
dx, dy = 805 - 820, 612 - 708
H2 = np.zeros((Hh, Ww, 4), np.uint8); H2[..., :3] = h; H2[..., 3] = hm*255
L = Image.new('RGBA', (Ww, Hh), (0, 0, 0, 0)); L.alpha_composite(Image.fromarray(H2), (0, 0)) 
L = L.transform((Ww, Hh), Image.AFFINE, (1, 0, -dx, 0, 1, -dy))
la = np.array(L); newm = la[..., 3] > 127
o = b.copy(); o[om & ~newm] = (0, 255, 0)
# below his new chin, keep take 10's neck and collar: only clear old-head pixels above the collar line
out = Image.fromarray(o.astype(np.uint8)).convert('RGBA'); out.alpha_composite(L)
out.convert('RGB').save(OUT); print('saved', OUT)
