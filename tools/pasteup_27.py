"""#27 paste-up (RULES 17 method): take 4 is him (his shirt, his build); move his right arm in pixels to the BRITs key frame's
geometry, then Gemini only tidies the joins. Target, in his head heights from the centre of his head: spoon hand at ear level about
1.3 heads out, forearm near vertical (about 10 deg in), elbow out at chest height (worked out from the key frame at 1.3 s)."""
import math, sys
import numpy as np
from PIL import Image, ImageDraw
src = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/uploads/525eb6f5-image.jpg'
im = Image.open(src).convert('RGB'); a = np.array(im).astype(int); Hh, Ww = a.shape[:2]
green = (a[..., 1] > 170) & (a[..., 0] < 120) & (a[..., 2] < 120)
def poly_mask(pts):
    m = Image.new('L', (Ww, Hh), 0); ImageDraw.Draw(m).polygon(pts, fill=255); return np.array(m) > 0
def side(p, q, pts_x, pts_y):   # >0 on one side of line p->q
    return (q[0]-p[0])*(pts_y-p[1]) - (q[1]-p[1])*(pts_x-p[0])
from scipy import ndimage as nd
S = (800, 700); E = (560, 930); CROTCH = (662, 758); ELB_IN = (604, 985)   # the split runs down the rolled cuff: forearm and elbow on its left, sleeve on its right
arm_zone = poly_mask([(420, 240), (840, 240), (835, 690), (795, 1010), (400, 1010)])
arm = arm_zone & ~green
arm = nd.binary_dilation(arm, iterations=4) & arm_zone          # take the anti-aliased edge with it, so no ghost line is left behind
yy, xx = np.mgrid[0:Hh, 0:Ww]
spoon_lower = poly_mask([(686, 648), (735, 628), (762, 640), (775, 792), (735, 804), (698, 788)])
left_of = side(CROTCH, ELB_IN, xx, yy)
on_left = (left_of > 0) if side(CROTCH, ELB_IN, 470, 900) > 0 else (left_of < 0)       # the side the elbow bulge is on
sleeve_top = poly_mask([(662, 758), (700, 735), (800, 688), (845, 688), (845, 770), (662, 770)])
fore = arm & (((yy < 758) & ~sleeve_top) | ((yy >= 758) & on_left))                    # above the cuff: forearm, hand, spoon; below: split along the cuff
fore = fore | (arm & spoon_lower)                               # the spoon's lower handle goes with the hand
upper = arm & ~fore
def layer(mask):
    L = np.zeros((Hh, Ww, 4), np.uint8); L[..., :3] = a; L[..., 3] = mask*255; return Image.fromarray(L, 'RGBA')
def rot_pt(p, c, deg):         # PIL-style: positive deg turns anticlockwise on screen
    r = math.radians(deg); x, y = p[0]-c[0], p[1]-c[1]
    return (c[0] + x*math.cos(r) + y*math.sin(r), c[1] - x*math.sin(r) + y*math.cos(r))
A1 = -10                        # the whole arm up about the shoulder: elbow rises and goes out
A2 = 28                         # then the forearm, hand and spoon turn out about the new elbow: forearm near vertical
base = im.copy(); b = np.array(base); b[arm] = (0, 255, 0); base = Image.fromarray(b.astype(np.uint8)).convert('RGBA')
ul = layer(upper); d = ImageDraw.Draw(ul)
d.polygon([(694, 740), (735, 716), (772, 700), (775, 792), (735, 804), (698, 788)], fill=(255, 255, 255, 255))   # the sleeve behind where the spoon was (below its top edge only)
d.line([(690, 742), (735, 716), (770, 700)], fill=(25, 30, 60, 255), width=7)                                        # its top edge, carried on
up = ul.rotate(A1, center=S, resample=Image.BICUBIC)
E2 = rot_pt(E, S, A1)
fo = layer(fore).rotate(A1, center=S, resample=Image.BICUBIC).rotate(A2, center=E2, resample=Image.BICUBIC)
out = base.copy(); out.alpha_composite(up); out.alpha_composite(fo)
hand0 = (700, 590); hand = rot_pt(rot_pt(hand0, S, A1), E2, A2)
# close the gaps the cuts left in the sleeve and at the shoulder: fill them white for Gemini to tidy (RULES 17: it only tidies joins)
o = np.array(out.convert('RGB')).astype(int); g2 = (o[..., 1] > 170) & (o[..., 0] < 120) & (o[..., 2] < 120)
zone = poly_mask([(420, 560), (860, 560), (860, 1010), (420, 1010)])
fig = ~g2 & zone
closed = nd.binary_fill_holes(nd.binary_closing(fig, iterations=14)) & zone
o[closed & g2] = (255, 255, 255)
# ghosts: anything left where the old arm was, not covered by the moved arm or the fill, goes back to flat green
newcov = (np.array(up)[..., 3] > 20) | (np.array(fo)[..., 3] > 20) | closed
old = nd.binary_dilation(arm_zone & ~green, iterations=9) & arm_zone
o[old & ~newcov] = (0, 255, 0)
Image.fromarray(o.astype(np.uint8)).save('/home/claude/posekit/pasteups/27 move paste-up.png')
print('elbow', tuple(round(v) for v in E2), '| hand', tuple(round(v) for v in hand), '(target about 541, 470)')
