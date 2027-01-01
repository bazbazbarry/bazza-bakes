"""#27 app composition (Baz, 1 Jan): on the phone he sits right of where he was, clear of the back arrow with room left of the spoon;
the mirror ball and the sparkles beside it a little right of where they were, the two that would fall off the screen tucked inside;
the phone and case a touch right. Sprites are moved whole (never redrawn); the cord is trimmed to stop inside the screen."""
import numpy as np
from PIL import Image
a = np.array(Image.open('/tmp/t12s.png').convert('RGB')).astype(int); H, W = a.shape[:2]
def isg(z): return (z[..., 1] > 170) & (z[..., 0] < 120) & (z[..., 2] < 120)
def ism(z): return (z[..., 0] > 200) & (z[..., 2] > 200) & (z[..., 1] < 100)
def move(box, dx, dy, bg):
    x0, y0, x1, y1 = box; blk = a[y0:y1, x0:x1].copy(); keep = ~(isg(blk) | ism(blk))
    a[y0:y1, x0:x1][keep] = bg
    t = a[y0 + dy:y1 + dy, x0 + dx:x1 + dx]; t[keep] = blk[keep]
G, M = (0, 255, 0), (255, 0, 255)
for (cx, cy), (dx, dy) in [((1460, 265), (-266, 0)), ((1310, 440), (-266, 0)), ((1580, 625), (-266, 0)),
                           ((2010, 745), (-280, 0))]:   # sparkles: the two on the right tucked inside
    move((cx - 38, cy - 38, cx + 38, cy + 38), dx, dy, G)
move((1600, 0, 1960, 725), -266, 0, G)                         # the ball and its cord
move((2090 - 40, 440 - 40, 2090 + 40, 440 + 40), -367, -140, G)   # after the ball, so it isn't dragged onto the cord
move((1600, 1256, 2020, H), -290, -14, M)                      # (14 px up, so nothing hangs deeper than the stage allows)                        # the phone and case
a[:150] = G
a[1429:, :1300] = M                                             # the apron ties' tips, a few px, so the cut needs no padding (which made the page scroll sideways)                                                    # the cord stops inside the screen
Image.fromarray(a.astype(np.uint8)).save('/tmp/t12c.png'); print('ok')
