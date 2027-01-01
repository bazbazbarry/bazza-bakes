"""#31 Flour Times lead picture: Gemini take 3 (approved line art) keyed off green and magenta and set on the paper's picture-box
salmon, the counter as the darker table with a navy edge and a flat shadow under the foot. Cropped 4:3."""
import numpy as np
from PIL import Image, ImageDraw
import sys
JOBS = {'lead': dict(src='library/approved-scenes/source/31 lead picture take 3.jpg', ct=1512, shadow=(430, 1628, 885, 1676), crop=(120, 330, 1861, 1396), out='library/props/Flour Times lead picture.png'),
        'jar':  dict(src='library/approved-scenes/source/31 jar picture take 1.jpg', ct=1687, shadow=(360, 1924, 990, 1968), crop=(0, 0, 2048, 2048), out='library/props/Flour Times jar picture.png')}
J = JOBS[sys.argv[1] if len(sys.argv) > 1 else 'lead']; SRC = J['src']
NV = (22, 34, 71); PIC = (238, 199, 176)
def mix(a, b, t): return tuple(round(a[i]*(1-t)+b[i]*t) for i in range(3))
TAB = mix(PIC, NV, 0.1); SHD = mix(PIC, NV, 0.3)
A = np.array(Image.open(SRC).convert('RGB')).astype(float); H, W, _ = A.shape
r, g, b = A[..., 0], A[..., 1], A[..., 2]
gsp = np.clip(g - np.maximum(r, b), 0, None)                     # green spill
msp = np.clip(np.minimum(r, b) - g, 0, None)                     # magenta spill
al = np.clip(1 - np.maximum(gsp/120, msp/110), 0, 1)
A[..., 1] -= gsp*0.9; A[..., 0] -= msp*0.5; A[..., 2] -= msp*0.5   # pull the spill out of the edge pixels
CT = J['ct']
bg = Image.new('RGB', (W, H), PIC); d = ImageDraw.Draw(bg); d.rectangle((0, CT, W, H), fill=TAB)
d.ellipse(J['shadow'], fill=SHD)                      # the shadow right under the foot
d.line((0, CT, W, CT), fill=NV, width=10)
fg = Image.fromarray(np.dstack([np.clip(A, 0, 255), al*255]).astype(np.uint8), 'RGBA')
bg.paste(fg, (0, 0), fg)
X0, Y0, CW, CH = J['crop']; out = bg.crop((X0, Y0, X0+CW, Y0+CH))
out.save(J['out']); print(out.size, 'crop origin', X0, Y0)
