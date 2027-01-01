import sys, os; sys.path.insert(0, '/home/claude/posekit/tools')
import numpy as np
from PIL import Image, ImageDraw
import tee_27 as T, tee_27_s as S, tee_27_b as B
W = T.W
# the row's outer sparkle tips on KNEAD's outer edges; a point reads short of a straight edge, so the tips overshoot by 1%
for name, gap, sp in (('S6w', 0.7, 0.62), ('S6w2', 0.55, 0.75)):
    blk = S.row([S.spark(sp), 'BARRY', 'STYLES', S.spark(sp)], 1.01*W, 0.16, gap=gap)
    blk.x0 += round(0.005*W); blk.x1 -= round(0.005*W)        # centre on the letters' measure
    im = S.stack(blk); im.save(os.path.join(S.OUT, name + '.png'))
    # check: KNEAD's ink edges against the sparkle tips
    a = np.array(im)[..., 3] > 100; rows = np.where(a.any(1))[0]
    print(name, im.size)
cells = [('S6  as before', Image.open(os.path.join(S.OUT, 'S6.png'))), ('S6 wide: sparkle tips on KNEAD\u2019s edges', Image.open(os.path.join(S.OUT, 'S6w.png'))),
         ('S6 wide, bigger sparkles, tighter', Image.open(os.path.join(S.OUT, 'S6w2.png')))]
B.sheet(cells, '/home/claude/posekit/review/27 S6 wide.jpg', cols=3, cw=720, ch=700)
B.mockups([('S6 wide', cells[1][1]), ('S6 wide, bigger sparkles', cells[2][1])])
os.replace('/home/claude/posekit/review/27 B tee mockups.jpg', '/home/claude/posekit/review/27 S6 wide on the tee.jpg')
