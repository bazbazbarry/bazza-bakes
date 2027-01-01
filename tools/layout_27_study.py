"""#27 layout from Baz's anatomy study (1 Jan: 'this anatomical drawing is the exact pose we should be mimicking'). The study's
figure, head to hips, cut out of its paper and set in our scene where he stands (left of the middle, behind the counter), over the
props already placed in take 7 (apron heap on the left, phone and AirPods case on the right, mirror ball and sparkles above right).
Gemini copies the pose from it; his face, build, size and style come from the approved references."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
STUDY = '/home/claude/posekit/library/reference-photos/27/Pose study, anatomy (from Baz).jpg'
TAKE7 = '/mnt/user-data/uploads/8bd55e5e-image.jpg'
OUT = '/home/claude/posekit/layouts/27 Study layout.png'
W, H, CT = 2576, 1449, 1251
st = Image.open(STUDY).convert('RGB'); k = st.size[0]/1484
a = np.array(st).astype(float)
def K(b): return tuple(round(v*k) for v in b)
# labels out (as in the clean study)
def paper(b):
    x0, y0, x1, y1 = K(b); pad = 12
    ring = np.concatenate([a[max(y0-pad,0):y0, x0:x1].reshape(-1, 3), a[y1:y1+pad, x0:x1].reshape(-1, 3)])
    col = np.median(ring, axis=0); m = Image.new('L', st.size, 0); ImageDraw.Draw(m).rectangle((x0, y0, x1, y1), fill=255)
    m = np.array(m.filter(ImageFilter.GaussianBlur(4)))[..., None]/255.; a[:] = a*(1 - m) + col*m
for b in [(790, 95, 1460, 228), (880, 310, 1090, 362), (812, 428, 1012, 518), (928, 1022, 1040, 1098)]: paper(b)
x0, y0, x1, y1 = K((60, 170, 1010, 1330)); fig = a[y0:y1, x0:x1]
lum = fig.mean(2); dark = lum < 150
# the paper: everything light that the border reaches through gaps no wider than the closing; plus the enclosed paper holes
closed = nd.binary_closing(dark, iterations=3)
lab, n = nd.label(~closed)
edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
paperm = np.isin(lab, list(edge))
pap = np.median(fig[:40, :40].reshape(-1, 3), axis=0)
sizes = nd.sum(np.ones_like(lab), lab, range(1, n + 1)); stds = nd.standard_deviation(lum, lab, range(1, n + 1))
means = nd.mean(lum, lab, range(1, n + 1))
for i in range(1, n + 1):                                   # big, plain, paper-coloured holes (between his arm and body, say)
    if sizes[i-1] > 1200 and stds[i-1] < 14 and abs(means[i-1] - pap.mean()) < 16: paperm |= lab == i
figm = ~paperm
figm = nd.binary_opening(figm, iterations=1)
lab2, n2 = nd.label(figm); figm = lab2 == (1 + int(np.argmax(nd.sum(figm, lab2, range(1, n2 + 1)))))
rgba = np.dstack([fig, figm*255]).clip(0, 255).astype(np.uint8)
F = Image.fromarray(rgba, 'RGBA')
# place: head top at about y 290, fingertips of the hip hand just above the counter, head centred about x 820 (as in the takes)
sc = 0.95; F = F.resize((round(F.width*sc), round(F.height*sc)), Image.LANCZOS)
ox = round(820 - (516*k - x0)*sc); oy = round(290 - (195*k - y0)*sc)
t7 = np.array(Image.open(TAKE7).convert('RGB'))
canvas = np.zeros((H, W, 3), np.uint8); canvas[:] = (0, 255, 0); canvas[CT:] = (255, 0, 255)
for (bx0, by0, bx1, by1) in [(1590, 0, 2160, 720), (1410, 215, 1510, 310), (1270, 400, 1350, 480), (1540, 580, 1620, 660), (1950, 700, 2060, 790),
                             (2040, 390, 2140, 490), (200, 1200, 1120, H), (1600, 1250, 2010, H)]:   # ball, each sparkle, apron, phone and case
    canvas[by0:by1, bx0:bx1] = t7[by0:by1, bx0:bx1]
L = Image.fromarray(canvas).convert('RGBA'); Fa = np.array(F); yy = np.arange(Fa.shape[0])[:, None] + oy
Fa[..., 3] = np.where(yy >= CT, 0, Fa[..., 3]); L.alpha_composite(Image.fromarray(Fa), (ox, oy))
L.convert('RGB').save(OUT); print('saved', OUT, 'offset', ox, oy)
