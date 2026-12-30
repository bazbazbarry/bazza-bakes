"""Thin a flat prop's edge and/or flatten its viewing angle on a final prop sheet, in place.

Usage: python3 tools/thin_prop.py "<sheet name>" <item> <edge_rows_to_remove> [face_squash] [--check]

How it works: the top face (the biggest region inside the navy outline, plus its outline and
anything on it) is lifted off as one layer, optionally squashed vertically about its front edge
(a lower, flatter view), and moved down by the given rows over the side faces. The side faces
stay put, so the bottom outline never moves. Everything the top face no longer covers turns
green. Nothing is redrawn, so the line work stays as approved.
"""
import sys, os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(__file__))
from build_prompt import items, KIT

def thin(sheet, item, d, f=1.0, save=True):
    p = os.path.join(KIT, 'library/props', sheet + '.jpg')
    im = Image.open(p).convert('RGB'); A = np.asarray(im).astype(int)
    x0, y0, x1, y1 = items(sheet)[item]
    pad = 14; X0, Y0, X1, Y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
    a = A[Y0:Y1, X0:X1].copy()
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    G = np.median(A[(A[..., 1] > 200) & (A[..., 0] < 90) & (A[..., 2] < 90)], 0).astype(int)
    grn = (g > 170) & (r < 140) & (b < 140)
    board = nd.binary_fill_holes(~grn)
    lab, n = nd.label(board)
    board = lab == (np.argmax(nd.sum(board, lab, range(1, n + 1))) + 1)
    board = nd.binary_fill_holes(board)
    barrier = (a.sum(2) < 250) & ~grn
    inner, n = nd.label(board & ~barrier)
    top_in = inner == (np.argmax(nd.sum(np.ones_like(inner), inner, range(1, n + 1))) + 1)
    top = nd.binary_fill_holes(nd.binary_dilation(top_in, iterations=6) & board)
    ys, xs = np.where(top); ty0, ty1 = ys.min(), ys.max() + 1
    layer = np.where(top[..., None], a, -1)[ty0:ty1]
    h = ty1 - ty0; nh = int(round(h * f))
    if nh != h:
        L = Image.fromarray(np.clip(layer, 0, 255).astype(np.uint8)).resize((layer.shape[1], nh), Image.LANCZOS)
        M = Image.fromarray((top[ty0:ty1] * 255).astype(np.uint8)).resize((layer.shape[1], nh), Image.LANCZOS)
        Lp = np.asarray(L).astype(int); Mk = np.asarray(M) > 127
    else:
        Lp = np.clip(layer, 0, 255); Mk = top[ty0:ty1]
    out = a.copy()
    out[top] = G
    ny1 = ty1 + d; ny0 = ny1 - nh
    sub = out[ny0:ny1]; sub[Mk] = Lp[Mk]; out[ny0:ny1] = sub
    # side faces only show below the moved top face: clear any end-line stubs left above it
    newtop = np.zeros_like(top); newtop[ny0:ny1] = Mk
    side = board & ~top
    for x in range(out.shape[1]):
        ty = np.where(newtop[:, x])[0]
        sy = np.where(side[:, x] & ~newtop[:, x])[0]
        lim = ty.max() if len(ty) else out.shape[0]
        out[sy[sy < lim], x] = G
    # green fringe pixels left from the old outline edge
    gl = (out[..., 1] > 150) & (out[..., 0] < 150) & (out[..., 2] < 150)
    out[gl] = G
    A2 = A.copy(); A2[Y0:Y1, X0:X1] = out
    res = Image.fromarray(np.clip(A2, 0, 255).astype(np.uint8))
    if save:
        res.save(p, quality=95)
    return res, (X0, Y0, X1, Y1)

if __name__ == '__main__':
    sheet, item, d = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    f = float(sys.argv[4]) if len(sys.argv) > 4 and not sys.argv[4].startswith('--') else 1.0
    res, box = thin(sheet, item, d, f, save='--check' not in sys.argv)
    res.crop(box).save('/tmp/thin_check.png')
    print('done', box)
