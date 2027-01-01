"""#27 mock for Gemini (Baz, 1 Jan: pixel edits are mocks, never finals): take 11 (his look, the move) leaned back towards take 10's
energy, as one piece about his waist at the counter. Unlike pasteup_27b it only carries his TORSO down behind the counter (never his
fingers, which made droopy streaks) and never fills the gaps round his arms (which made white patches); only the thin wedge the turn
opens at the counter edge is filled, and only inside his torso."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
SRC, LEAN, OUT = sys.argv[1], float(sys.argv[2]), sys.argv[3]
X0, X1 = int(sys.argv[4]), int(sys.argv[5])                                       # his torso's columns at the counter
im = Image.open(SRC).convert('RGB'); a = np.array(im).astype(int); Hh, Ww = a.shape[:2]
g = (a[..., 1] > 170) & (a[..., 0] < 120) & (a[..., 2] < 120); mg = (a[..., 0] > 200) & (a[..., 2] > 200) & (a[..., 1] < 80)
CT = int(np.median([np.argmax(mg[:, x]) for x in range(0, Ww, 50) if mg[:, x].any()]))
fig = ~g & ~mg; fig[CT - 10:] = False                                              # never the counter's edge line
lab, n = nd.label(nd.binary_dilation(fig, iterations=2)); k = 1 + int(np.argmax(nd.sum(fig, lab, range(1, n + 1))))
body = nd.binary_dilation(fig & (lab == k), iterations=2) & (lab == k)
px = (X0 + X1)/2; py = float(CT)
A = np.zeros((Hh, Ww, 4), np.uint8); A[..., :3] = a; A[..., 3] = body*255
row = A[CT - 24].copy(); row[:X0] = 0; row[X1:] = 0                                 # torso only, from a clean row of shirt
if len(sys.argv) > 6:                                                                # under the hand: plain hip, only its outer outline carried down
    c0 = int(sys.argv[6]); row[c0:X1 - 8, :3] = 255; row[c0:X1 - 8, 3] = 255
A[CT - 10:CT + 90] = row[None]                                                      # below his fingertips, so the hand stays whole
L = Image.fromarray(A, 'RGBA').rotate(LEAN, center=(px, py), resample=Image.BICUBIC)
base = a.copy(); base[body] = (0, 255, 0)
out = Image.fromarray(base.astype(np.uint8)).convert('RGBA'); La = np.array(L); La[CT:, :, 3] = 0; out.alpha_composite(Image.fromarray(La))
o = np.array(out.convert('RGB')).astype(int); o[CT:] = a[CT:]
def green(z): return (z[..., 1] > z[..., 0] + 60) & (z[..., 1] > z[..., 2] + 60)
box = (slice(CT - 110, CT), slice(300, X0 - 20)); fix = green(o[box]) & ~green(a[box]); o[box][fix] = a[box][fix]   # the apron's loop, put back
gr = green(o); gr[CT:] = False; lab2, n2 = nd.label(gr); bg = lab2 == lab2[5, 5]
pocket = gr & ~bg; pocket[:CT - 150] = False; o[pocket] = 255                        # only small green pockets the turn left by the counter, under his hand
if len(sys.argv) > 6:                                                                # the hip's outline, drawn down the new edge under the hand
    pts = []
    for y in range(CT - 48, CT, 4):
        w = np.where((o[y, 1150:1236].min(1) > 200))[0]
        if len(w): pts.append((1150 + w.max() + 3, y))
    from PIL import ImageDraw
    im2 = Image.fromarray(o.astype(np.uint8)); dd = ImageDraw.Draw(im2)
    if len(pts) > 2: dd.line(pts, fill=(17, 31, 57), width=7, joint='curve')
    o = np.array(im2).astype(int); o[CT:] = a[CT:]
Image.fromarray(o.astype(np.uint8)).save(OUT); print('counter', CT, 'pivot', round(px), 'lean', LEAN)
