"""#27 paste-up B (RULES 17), from take 4 (him in his own shirt), against the BRITs stills (library/reference-photos/27):
take 4's arms already match the stills (spoon hand up by his cheek, elbow down and out; back of the other hand on his hip, elbow
out), so the arms stay. What the stills have that take 4 lacks is the body line: his upper body leans towards the mic side with the
hip-side shoulder higher (the hips pushed the other way, behind the counter), and his head tips towards the mic, chin tucked.
So: the whole figure above the counter turns LEAN degrees about his waist, then his head a further HEAD degrees about his neck."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
src = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/uploads/525eb6f5-image.jpg'
LEAN = float(sys.argv[2]) if len(sys.argv) > 2 else 6; HEAD = float(sys.argv[3]) if len(sys.argv) > 3 else 5
OUT = sys.argv[4] if len(sys.argv) > 4 else '/home/claude/posekit/pasteups/27 lean paste-up.png'
im = Image.open(src).convert('RGB'); a = np.array(im).astype(int); Hh, Ww = a.shape[:2]
green = (a[..., 1] > 170) & (a[..., 0] < 120) & (a[..., 2] < 120)
mag = (a[..., 0] > 200) & (a[..., 2] > 200) & (a[..., 1] < 80)
CT = int(np.median([np.argmax(mag[:, x]) for x in range(0, Ww, 50) if mag[:, x].any()]))
fig = ~green & ~mag; fig[CT - 12:] = False                                 # the counter edge (and any line Gemini drew along it) is not him
lab, n = nd.label(nd.binary_dilation(fig, iterations=2)); sizes = nd.sum(fig, lab, range(1, n + 1))
body_lab = 1 + int(np.argmax(sizes)); body = fig & (lab == body_lab)              # him (hands, spoon, tie all touch him); not the ball or sparkles
body = nd.binary_dilation(body, iterations=3) & (lab == body_lab)
ys, xs = np.where(body); waist = (float(np.median(xs[ys > CT - 40])), float(CT))
# extend him down into the counter so the turn never lifts a corner off it
A = np.zeros((Hh, Ww, 4), np.uint8); A[..., :3] = a; A[..., 3] = body * 255
A[CT - 12:CT + 80] = np.repeat(A[CT - 14:CT - 13], 92, axis=0)                          # his body carried on down behind the counter
L = Image.fromarray(A, 'RGBA').rotate(LEAN, center=waist, resample=Image.BICUBIC)
# his head: everything of him above his collar, turned further about his neck
neck = None
Lr = np.array(L); col = Lr[..., 3] > 40
hy = np.where(col.any(1))[0].min()
head_rows = slice(hy, hy + int(0.42 * (CT - hy)))
hx = np.where(col[head_rows].any(0))[0]; hx = hx[(hx > waist[0] - 380) & (hx < waist[0] + 260)]   # his head, not the spoon
headmask = np.zeros_like(col); cx = int(np.median(hx)); headmask[hy:hy + int(0.42 * (CT - hy)), cx - 260:cx + 260] = True
headmask &= col
neck = (cx, hy + int(0.42 * (CT - hy)))
H = Lr.copy(); H[..., 3] = np.where(headmask, H[..., 3], 0)
Hl = Image.fromarray(H, 'RGBA').rotate(HEAD, center=neck, resample=Image.BICUBIC)
Lr[..., 3] = np.where(headmask, 0, Lr[..., 3]); L = Image.fromarray(Lr, 'RGBA'); L.alpha_composite(Hl)
base = a.copy(); base[body] = (0, 255, 0); out = Image.fromarray(base.astype(np.uint8)).convert('RGBA'); out.alpha_composite(L)
o = np.array(out.convert('RGB')); o[CT:][mag[CT:] | (o[CT:, :, 1] < 250) & ~((a[CT:] < 100).all(2))] = o[CT:][mag[CT:] | (o[CT:, :, 1] < 250) & ~((a[CT:] < 100).all(2))]
o[CT:] = a[CT:]                                                                          # the counter and what lies on it, untouched
La = np.array(L)[..., 3] > 40; band = np.zeros_like(La); band[CT - 12:CT] = True; o[band & ~La] = (0, 255, 0)   # no line along the counter's top edge
# fill the wedge the turn opened between his body and the counter, and small gaps at the neck, white (Gemini tidies)
g2 = (o[..., 1] > 170) & (o[..., 0] < 120) & (o[..., 2] < 120)
him = ~g2 & ~((o[..., 0] > 200) & (o[..., 2] > 200) & (o[..., 1] < 80)); him[CT:] = False
closed = nd.binary_fill_holes(nd.binary_closing(him, iterations=10)); closed[CT:] = False
o[closed & g2] = (255, 255, 255)
Image.fromarray(o.astype(np.uint8)).save(OUT)
print('counter', CT, 'waist pivot', tuple(round(v) for v in waist), 'neck pivot', neck, 'lean', LEAN, 'head', HEAD)
