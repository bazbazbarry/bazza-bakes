"""#31 final: lay the finished Flour Times onto take 5's paper. Each page is a Coons patch through the page's four edges
(measured off the take), the art warped into it by an inverse map, clipped to the front sheet; his two hands kept on top;
the loose sheets behind recoloured to a deeper salmon; the counter line cleared."""
import numpy as np, cv2
from PIL import Image, ImageDraw
from scipy.interpolate import griddata
import sys
CLEAN = len(sys.argv) > 1 and sys.argv[1] == 'clean'
TAKE = 'library/approved-scenes/source/31 take 5 clean.jpg' if CLEAN else 'library/approved-scenes/source/31 take 5.jpg'; ART = 'library/props/Flour Times (paper).png'
T = np.array(Image.open(TAKE).convert('RGB')); H, W, _ = T.shape
A = np.array(Image.open(ART).convert('RGB')); AH, AW, _ = A.shape
if not CLEAN:
    FT, FB = (1845, 647), (1845, 1360)                        # the fold, top and bottom
    LEFT = dict(top=[(1270, 577), (1560, 610), FT], bot=[(1297, 1295), (1570, 1335), FB], outer=[(1270, 577), (1281, 940), (1297, 1295)])
    RIGHT = dict(top=[FT, (2110, 612), (2385, 585)], bot=[FB, (2100, 1318), (2355, 1277)], outer=[(2385, 585), (2332, 930), (2355, 1277)])
else:                                                          # Gemini's clean redraw of the mock-up (11:31)
    FT, FB = (1840, 650), (1840, 1358)
    LEFT = dict(top=[(1270, 578), (1560, 610), FT], bot=[(1290, 1300), (1560, 1335), FB], outer=[(1270, 578), (1278, 940), (1290, 1300)])
    RIGHT = dict(top=[FT, (2120, 620), (2405, 588)], bot=[FB, (2090, 1338), (2355, 1313)], outer=[(2405, 588), (2352, 930), (2355, 1313)])
def curve(p, t):                                              # quadratic through three points at t = 0, 0.5, 1
    p0, p1, p2 = [np.array(q, float) for q in p]; c = 2*p1 - 0.5*(p0 + p2)
    return ((1-t)**2)[:, None]*p0 + (2*(1-t)*t)[:, None]*c + (t**2)[:, None]*p2
def coons(pg, left_is_outer, n=60, m=40):
    u = np.linspace(0, 1, n); v = np.linspace(0, 1, m)
    top, bot = curve(pg['top'], u), curve(pg['bot'], u)        # both run left to right across the page
    outer = curve(pg['outer'], v); fold = np.stack([np.linspace(FT[0], FB[0], m), np.linspace(FT[1], FB[1], m)], 1)
    Lc, Rc = (outer, fold) if left_is_outer else (fold, outer)
    P00, P10, P01, P11 = top[0], top[-1], bot[0], bot[-1]
    U, V = np.meshgrid(u, v)
    X = (1-V)[..., None]*top[None] + V[..., None]*bot[None] + (1-U)[..., None]*Lc[:, None] + U[..., None]*Rc[:, None] \
        - ((1-U)*(1-V))[..., None]*P00 - (U*(1-V))[..., None]*P10 - ((1-U)*V)[..., None]*P01 - (U*V)[..., None]*P11
    return U, V, X
out = T.astype(float).copy()
mask_all = np.zeros((H, W), bool)
for pg, lo, a0, a1 in ((LEFT, True, 0, AW//2), (RIGHT, False, AW//2, AW)):
    U, V, X = coons(pg, lo)
    xs, ys = X[..., 0].ravel(), X[..., 1].ravel()
    x0, x1, y0, y1 = int(xs.min())-2, int(xs.max())+3, int(ys.min())-2, int(ys.max())+3
    gx, gy = np.meshgrid(np.arange(x0, x1), np.arange(y0, y1))
    su = griddata((xs, ys), U.ravel(), (gx, gy), method='linear'); sv = griddata((xs, ys), V.ravel(), (gx, gy), method='linear')
    ok = ~np.isnan(su)
    mx = (a0 + np.nan_to_num(su)*(a1 - a0 - 1)).astype(np.float32); my = (np.nan_to_num(sv)*(AH-1)).astype(np.float32)
    warped = cv2.remap(A, mx, my, cv2.INTER_AREA if False else cv2.INTER_LINEAR)
    reg = out[y0:y1, x0:x1]; reg[ok] = warped[ok]; mask_all[y0:y1, x0:x1] |= ok
# his hands on top (measured polygons round his fingers)
RH = [(1272,890),(1310,847),(1340,840),(1415,845),(1434,856),(1436,875),(1425,882),(1447,902),(1456,920),(1452,935),(1442,942),(1441,955),(1437,970),(1425,977),(1420,995),(1410,1000),(1365,1005),(1327,1015),(1310,1010),(1272,1000)]
LH = [(1977,590),(1990,545),(2025,520),(2100,515),(2150,530),(2180,560),(2185,585),(2170,610),(2157,625),(2142,635),(2135,660),(2125,672),(2100,684),(2080,682),(2065,676),(2064,666),(2059,642),(2050,613),(2022,598),(1995,597)]
from scipy import ndimage
dark = T.astype(int).sum(2) < 330
hm = np.zeros((H, W), bool)
# right hand: fill it from its own outline (the one big navy stroke round it), closed along the wrist, so paper shows between the fingertips
pm = Image.new('L', (W, H), 0); ImageDraw.Draw(pm).polygon(RH, fill=255); pm = np.array(pm) > 0
near = ndimage.binary_dilation(pm, iterations=10)
lab, n = ndimage.label(dark & near); sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n+1))
main = np.isin(lab, [i+1 for i in np.argsort(sizes)[-3:]])            # the hand's outline strokes
closed = Image.new('L', (W, H), 0); ImageDraw.Draw(closed).line(RH[-3:] + RH[:2], fill=255, width=7)
hm |= ndimage.binary_fill_holes(main | (np.array(closed) > 0)) & near
cut = Image.new('L', (W, H), 0); ImageDraw.Draw(cut).polygon([(1447,833),(1475,833),(1475,897),(1447,893)], fill=255)
hm &= ~(np.array(cut) > 0)            # stray print lines right of his index fingertip
hm[880:889, 1400:1456] &= ~dark[880:889, 1400:1456]   # a stray print line between his first two fingers
hm[845:876, 1437:1448] = False; hm[888:901, 1436:1457] = False   # print-line stubs off his fingertip
# left hand: its traced shape
pm = Image.new('L', (W, H), 0); ImageDraw.Draw(pm).polygon(LH, fill=255); hm |= np.array(pm) > 0
if CLEAN:   # Gemini's paper is salmon and his hands are white: take every white pixel near each hand, and its outline
    hm = np.zeros((H, W), bool)
    for poly in (RH, LH):
        pm = Image.new('L', (W, H), 0); ImageDraw.Draw(pm).polygon(poly, fill=255)
        loose = ndimage.binary_dilation(np.array(pm) > 0, iterations=28)
        white = T.astype(int).min(2) > 205
        lab, n = ndimage.label(white & loose); big = [i for i in range(1, n+1) if (lab == i).sum() > 150]
        hw = np.isin(lab, big)
        hm |= (ndimage.binary_dilation(hw, iterations=9) & (hw | dark)) & loose
out[hm] = T[hm]
# keep the take's own navy outline round the pages and down the fold
band = mask_all & ~ndimage.binary_erosion(mask_all, iterations=9)
fold = np.zeros((H, W), bool); yy = np.arange(FT[1], FB[1]); fold[yy, FT[0]-6:FT[0]+7] = True
keep = (band | fold) & dark & ~hm
out[keep] = T[keep]
# the loose sheets behind: white there turns deeper salmon, navy lines kept
BACK = np.array((236, 200, 180), float)
sm = Image.new('L', (W, H), 0); sd = ImageDraw.Draw(sm)
sd.polygon([(1262, 528), (1990, 560), (1990, 660), (1845, 647), (1560, 610), (1270, 577)], fill=255)      # above the left page
sd.polygon([(2185, 560), (2430, 520), (2432, 1290), (2355, 1277), (2332, 930), (2385, 585), (2185, 600)], fill=255)   # top right and the right side
sm = (np.array(sm) > 0) & ~mask_all & ~hm
wht = T.astype(int).min(2) > 170
out[sm & wht] = BACK
# clear the line along the counter's top edge
r, g, b = T[..., 0].astype(int), T[..., 1].astype(int), T[..., 2].astype(int)
mag = (r > 190) & (b > 190) & (g < 110); grn = (g > 180) & (r < 140) & (b < 140)
CT = int(np.argmax(mag[:, 60])); G = np.median(T[100:300, 100:300].reshape(-1, 3), 0); M = np.median(T[CT+30:CT+100, 60:300].reshape(-1, 3), 0)
for x in range(W):
    if grn[CT-16, x] and mag[CT+10, x]: out[CT-10:CT, x] = G; out[CT:CT+8, x] = M
# the dough round came out 27 cm across, not 20: shrink it to true size about the middle of its base (take 5 only)
O = np.uint8(np.clip(out, 0, 255))
if CLEAN:
    Image.fromarray(O).save('build/31/final/The weekend paper (clean base).png'); sys.exit()
r2, g2, b2 = [O[..., i].astype(int) for i in range(3)]
bg = ((g2 > 180) & (r2 < 140) & (b2 < 140)) | ((r2 > 190) & (b2 > 190) & (g2 < 110))
lab, n = ndimage.label(~bg); dm = lab == lab[1200, 478]
ring = ndimage.binary_dilation(dm, iterations=4) & ~dm
ys, xs = np.where(dm); bx0, bx1, by0, by1 = xs.min(), xs.max()+1, ys.min(), ys.max()+1
keepcol = ndimage.binary_dilation(dm[CT-14], iterations=2)                                   # the old counter line under the dough: keep it only inside the dough
dm[CT-12:CT+12] &= keepcol[None, :]
piece = np.dstack([O[by0:by1, bx0:bx1], (dm[by0:by1, bx0:bx1]*255).astype(np.uint8)])
er = dm | ring
O[er & (np.arange(H)[:, None] < CT)] = G.astype(np.uint8); O[er & (np.arange(H)[:, None] >= CT)] = M.astype(np.uint8)
k = 20/27.5; pc = Image.fromarray(piece, 'RGBA'); pc = pc.resize((round(pc.width*k), round(pc.height*k)), Image.LANCZOS)
cx, base = (bx0 + bx1)/2, by1; im2 = Image.fromarray(O); im2.paste(pc, (round(cx - pc.width/2), base - pc.height), pc)
A2 = np.array(im2); wy = A2[CT-14:CT+34].astype(int).min(2) > 200
cols = np.where(wy.any(0))[0]; dx0, dx1 = round(cx - pc.width/2), round(cx + pc.width/2)
wc = [c for c in cols if dx0 - 5 <= c <= dx1 + 5]; lo, hi = (min(wc), max(wc)) if wc else (dx0, dx1)
for x in list(range(bx0 - 6, lo - 2)) + list(range(hi + 3, bx1 + 6)):
    A2[CT-14:CT, x] = G.astype(np.uint8); A2[CT:CT+34, x] = M.astype(np.uint8)      # old counter-line stubs beside the shrunk dough
Image.fromarray(A2).save('build/31/final/The weekend paper.png'); print('counter', CT)
