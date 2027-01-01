"""#27 guide, last step: after the lean (pasteup_27b, 11 deg, no separate head turn), put back the apron's neck loop that the lean's
counter-edge clearing cut, and the AirPod in his near ear (our left) that take 6 dropped."""
import sys
import numpy as np
from PIL import Image, ImageDraw
PRE, LEANED, OUT = sys.argv[1:4]
p = np.array(Image.open(PRE).convert('RGB')).astype(int); o = np.array(Image.open(LEANED).convert('RGB')).astype(int)
def green(a): return (a[..., 1] > a[..., 0] + 60) & (a[..., 1] > a[..., 2] + 60)
box = (slice(1160, 1253), slice(380, 760))
fix = green(o[box]) & ~green(p[box]); o[box][fix] = p[box][fix]
im = Image.fromarray(o.astype(np.uint8)).convert('RGBA')
S = 4; L = Image.new('RGBA', (im.width*S, im.height*S), (0, 0, 0, 0)); d = ImageDraw.Draw(L); NV = (17, 31, 57, 255); WH = (255, 255, 255, 255)
ex, ey = [int(v) for v in sys.argv[4:6]]
stem = Image.new('RGBA', (40*S, 80*S), (0, 0, 0, 0)); sd = ImageDraw.Draw(stem)
sd.rounded_rectangle((13*S, 14*S, 27*S, 58*S), radius=7*S, fill=WH, outline=NV, width=5*S)
sd.ellipse((4*S, 2*S, 36*S, 28*S), fill=WH, outline=NV, width=5*S)
stem = stem.rotate(-20, expand=True, resample=Image.BICUBIC)                     # tilted with his head
L.alpha_composite(stem, (ex*S - stem.width//2, ey*S - 15*S))
im.alpha_composite(L.resize(im.size, Image.LANCZOS)); im.convert('RGB').save(OUT); print('saved', OUT)
