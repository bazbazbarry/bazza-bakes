"""Rescale one prop in a layout to true size, about the middle of its base, keeping everything else as drawn.

Usage (python): rescale(layout_png, box=(x0,y0,x1,y1), factor, out_png)
The prop is every pixel in the box that is not green, magenta or grey (his placeholder). Grey placeholder pixels are put
back on top afterwards, so his hands stay in front. Used only with Baz's OK on agreed layouts (they are final otherwise).
"""
from PIL import Image
import numpy as np

def rescale(src, box, f, out):
    im = Image.open(src).convert('RGB'); a = np.array(im).astype(int); H, W, _ = a.shape
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    grn = (g > 200) & (r < 90) & (b < 90); mag = (r > 200) & (g < 90) & (b > 200)
    grey = (abs(r - g) < 6) & (abs(g - b) < 6) & (r > 120) & (r < 215)
    ct = int(np.argmax(mag[:, W - 5]))
    x0, y0, x1, y1 = box
    m = np.zeros((H, W), bool); m[y0:y1, x0:x1] = True; m &= ~grn & ~mag & ~grey
    ys, xs = np.where(m); bx0, bx1, by0, by1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    crop = im.crop((bx0, by0, bx1, by1)); cm = Image.fromarray((m[by0:by1, bx0:bx1] * 255).astype(np.uint8))
    out_a = a.copy(); rows = np.arange(H)[:, None]
    out_a[m & (rows < ct)] = [0, 255, 0]; out_a[m & (rows >= ct)] = [255, 0, 255]
    nw, nh = int(crop.width * f), int(crop.height * f)
    cx = (bx0 + bx1) / 2; nx0 = int(cx - nw / 2); ny0 = by1 - nh
    o = Image.fromarray(out_a.astype(np.uint8))
    o.paste(crop.resize((nw, nh), Image.LANCZOS), (nx0, ny0), cm.resize((nw, nh), Image.LANCZOS))
    oa = np.array(o).astype(int); oa[grey] = a[grey]
    Image.fromarray(oa.astype(np.uint8)).save(out)
