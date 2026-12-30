"""Redraw poses: keep the approved still and take only the changed region from the Gemini take (RULES 1e).

Usage: python3 tools/redraw_composite.py <approved still> <take> <out> <x0,y0,x1,y1 as fractions of the frame>
The take is scaled to the still's size and lined up on the counter's top edge before the region is copied,
so his face, pose and everything outside the region stay exactly as approved.
"""
import sys
import numpy as np
from PIL import Image

def ct(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return int(np.argmax(((r > 200) & (g < 80) & (b > 200))[:, a.shape[1] - 40]))

ref, take, out, box = sys.argv[1:5]
R = Image.open(ref).convert('RGB'); W, H = R.size
A = np.asarray(R).astype(int); T = np.asarray(Image.open(take).convert('RGB').resize((W, H), Image.LANCZOS)).astype(int)
dy = ct(A) - ct(T)
fx0, fy0, fx1, fy1 = [float(v) for v in box.split(',')]
x0, y0, x1, y1 = int(fx0 * W), int(fy0 * H), int(fx1 * W), int(fy1 * H)
T = np.roll(T, dy, axis=0)
A[y0:y1, x0:x1] = T[y0:y1, x0:x1]
Image.fromarray(A.astype(np.uint8)).save(out, quality=95)
print('lined up by', dy, 'px; copied', (x0, y0, x1, y1))
