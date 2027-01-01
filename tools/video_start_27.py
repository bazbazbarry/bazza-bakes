"""#27 video start frame: the approved take 12 with the same sprite moves as the live app layout (tools/app_compose_27.py),
made clean for Gemini video: each sprite's old spot wiped to flat colour (halos included), counter top line kept, cord full height.
The video is cut afterwards with the app trims (cord, counter line, apron-tie tips)."""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
src = 'library/approved-scenes/Barry Styles.jpeg'
a = np.array(Image.open(src).convert('RGB')).astype(int); H, W = a.shape[:2]
G = np.median(a[20:120, 2200:2500].reshape(-1, 3), 0).astype(int)
M = np.median(a[1380:1440, 2300:2550].reshape(-1, 3), 0).astype(int)
def move(box, dx, dy, bg):
    x0, y0, x1, y1 = box; blk = a[y0:y1, x0:x1].copy()
    ink = np.abs(blk - bg).sum(2) > 40
    keep = nd.binary_dilation(ink, iterations=7)
    a[y0:y1, x0:x1][keep] = bg
    t = a[y0 + dy:y1 + dy, x0 + dx:x1 + dx]; t[keep] = blk[keep]
for (cx, cy), (dx, dy) in [((1460, 265), (-266, 0)), ((1310, 440), (-266, 0)), ((1580, 625), (-266, 0)),
                           ((2010, 745), (-280, 0))]:
    move((cx - 40, cy - 40, cx + 40, cy + 40), dx, dy, G)
move((1600, 0, 1960, 725), -266, 0, G)
move((2090 - 40, 440 - 40, 2090 + 40, 440 + 40), -367, -140, G)   # after the ball, so it isn't dragged onto the cord
move((1600, 1262, 2020, H), -290, -14, M)
Image.fromarray(a.astype(np.uint8)).save('library/approved-scenes/Barry Styles (video start).png'); print(G, M)
