"""#27 from take 10 (the study pose, Baz: 'drastically better'): his figure scaled up about his waist at the counter so his head and
build come back to his approved size (take 10's head, hair to chin, was about 350 px against 400 to 470 in the approved stills)."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
SRC, SC, OUT = sys.argv[1], float(sys.argv[2]), sys.argv[3]
im = Image.open(SRC).convert('RGB'); a = np.array(im).astype(int); Hh, Ww = a.shape[:2]
g = (a[..., 1] > 170) & (a[..., 0] < 120) & (a[..., 2] < 120); mg = (a[..., 0] > 200) & (a[..., 2] > 200) & (a[..., 1] < 80)
CT = int(np.median([np.argmax(mg[:, x]) for x in range(0, Ww, 50) if mg[:, x].any()]))
fig = ~g & ~mg; fig[CT - 6:] = False
lab, n = nd.label(nd.binary_dilation(fig, iterations=2)); body = fig & (lab == 1 + int(np.argmax(nd.sum(fig, lab, range(1, n + 1)))))
body = nd.binary_dilation(body, iterations=2) & (lab == 1 + int(np.argmax(nd.sum(fig, lab, range(1, n + 1)))))
ys, xs = np.where(body); px = float(np.median(xs[ys > CT - 40])); py = float(CT)
A = np.zeros((Hh, Ww, 4), np.uint8); A[..., :3] = a; A[..., 3] = body*255
A[CT - 6:CT + 60] = np.repeat(A[CT - 8:CT - 7], 66, axis=0)                           # carried on down behind the counter
c = 1/SC; aff = (c, 0, px - c*px, 0, c, py - c*py)
L = np.array(Image.fromarray(A, 'RGBA').transform((Ww, Hh), Image.AFFINE, aff, resample=Image.BICUBIC))
base = a.copy(); base[body] = (0, 255, 0)
out = Image.fromarray(base.astype(np.uint8)).convert('RGBA'); L[CT:, :, 3] = 0; out.alpha_composite(Image.fromarray(L))
o = np.array(out.convert('RGB')); o[CT:] = a[CT:]
Image.fromarray(o).save(OUT); print('counter', CT, 'pivot', round(px), 'scale', SC)
