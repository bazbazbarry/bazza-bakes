"""#27 tee print (S6 wide): the same block at three line spacings, measured and shown flat and at phone size."""
import os, numpy as np
from PIL import Image, ImageDraw
import tee_27 as T, tee_27_more as M, tee_27_s as S, tee_27_b as B
W = T.W; KIT = T.KIT
def block(k):
    nb = S.row([S.spark(0.62), 'BARRY', 'STYLES', S.spark(0.62)], 1.01*W, 0.16, gap=0.7); nb.x0 += round(0.005*W); nb.x1 -= round(0.005*W)
    body = M.body(); blocks = [nb] + body; m, g, at = T.compose(blocks, k=k); M.sparkles(m, blocks[3], at[3])
    return M.finish(m), g, [round(b.cap) for b in blocks]
cells = []
for k, lab in ((0.33, 'Now (k 0.33)'), (0.40, 'A touch more (k 0.40)'), (0.48, 'More (k 0.48)')):
    im, g, caps = block(k); im.save(os.path.join(S.OUT, f'S6w_k{int(k*100)}.png'))
    app = round(0.78/0.82*69*3); dev = [round(x*app/im.width, 1) for x in g]
    print(lab, 'ink gaps', g, 'caps', caps, '| on the phone, device px:', dev, '| CSS px:', [round(x/3, 1) for x in dev])
    cells.append((lab, im))
B.sheet(cells, os.path.join(KIT, 'review/27 Tee leading.jpg'), cols=3, cw=720, ch=700)
