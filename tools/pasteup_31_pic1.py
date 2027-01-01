"""#31 lead picture, take 2 -> paste-up (Baz 09:43): the shower cap at its true size (its elastic edge as wide as the rim it came off),
still hooked on the rim at the right, the rest blown up off the dough and flipped open like a lid on a hinge."""
import sys, numpy as np
from PIL import Image
ANG = float(sys.argv[1]) if len(sys.argv) > 1 else 60
t = Image.open('build/31/pic1c/take 2.jpg').convert('RGB'); T = np.array(t).astype(int); H, W, _ = T.shape
green = np.median(T[200:400, 1800:2100].reshape(-1, 3), 0).astype(int)
# clear the old small cap, its speed lines and its jolt lines off the dough's top; keep the dough
T[0:690, 760:W] = green
T[690:735, 1060:W] = green
SC = 0.74
src = Image.fromarray(np.uint8(T)); mag = np.median(T[1500:1700, 1800:2200].reshape(-1, 3), 0).astype(int); CTo = 1438
sw, sh = round(W*SC), round(H*SC); src = src.resize((sw, sh), Image.LANCZOS)
out = Image.new('RGB', (W, H), tuple(green)); CT = H - sh + round(CTo*SC)
out.paste(Image.new('RGB', (W, H - CT), tuple(mag)), (0, CT)); X0 = 110
out.paste(src, (X0, H - sh))
def mp(x, y): return (X0 + x*SC, H - sh + y*SC)
# the cap from the approved prop, keyed off its green
p = np.array(Image.open('/tmp/bowl.png').convert('RGB')).astype(int)[0:222]
r, g, b = p[..., 0], p[..., 1], p[..., 2]; al = np.where((g > 170) & (r < 140) & (b < 140), 0, 255)
cap = Image.fromarray(np.dstack([p, al]).astype(np.uint8), 'RGBA')
(rim_l, rim_y), (rim_r, _) = mp(165, 1128), mp(1310, 1128); rim_l, rim_r, rim_y = round(rim_l), round(rim_r), round(rim_y)
s = (rim_r - rim_l)*1.02/423; cap = cap.resize((round(cap.width*s), round(cap.height*s)), Image.LANCZOS)
piv = (round(455*s), round(195*s))                                  # the right end of its elastic edge
canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ox, oy = rim_r - piv[0], rim_y - piv[1]; canvas.paste(cap, (ox, oy), cap)
canvas = canvas.rotate(-ANG, center=(rim_r, rim_y), resample=Image.BICUBIC)
out.paste(canvas, (0, 0), canvas)
out.save('build/31/pic1c/2 Paste-up.jpg', quality=93); out.resize((W//3, H//3)).save('/tmp/pu.png'); print(cap.size, 'angle', ANG)
