"""#27 tee print (S6 wide) with even line spacing: every gap inside the phrase is the same, measured from one line's baseline
to the next line's cap height (the letters, not a comma's tail or an overshoot), and the gap under BARRY STYLES set apart.
The comma after DISCO must still clear OCCASIONALLY. by a measured margin, or every gap opens together.
Usage: python3 tools/tee_27_even.py -> review/27 Tee even spacing.jpg
"""
import os, numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt
import tee_27 as T, tee_27_more as M, tee_27_s as S, tee_27_b as B, tee_27_wide as WD
W = T.W; KIT = T.KIT; APP = round(0.78/0.82*69*3)

def baseline_of(t, px):
    f = T.font(px); fb = f.getbbox(t, anchor='ls'); return 20 - fb[1]          # where line() put the baseline in its mask

def build(G, NG):
    nb = S.row([S.spark(0.62), 'BARRY', 'STYLES', S.spark(0.62)], 1.01*W, 0.16, gap=0.7); nb.x0 += round(0.005*W); nb.x1 -= round(0.005*W)
    texts = ['KNEAD', 'ALL THE TIME.', 'DISCO,', 'OCCASIONALLY.']
    px = [T.fit('KNEAD', W), T.fit('ALL THE TIME.', W), T.fit('OCCASIONALLY.', W), T.fit('OCCASIONALLY.', W)]
    body = [T.line(t, p) for t, p in zip(texts, px)]; bases = [baseline_of(t, p) for t, p in zip(texts, px)]
    Wc = W + 800; C = np.zeros((4000, Wc), np.uint8)
    # the name: its letters' bottom is its baseline (all capitals; the sparkles sit on its middle)
    nh = nb.m.shape[0]; ys = np.where((nb.m > 100).any(1))[0]; name_base = ys.max()
    x = round(Wc/2 - (nb.x0 + nb.x1)/2); WD.paste(C, nb.m, x, 0); prev_base = name_base; at = []
    for i, (b, base) in enumerate(zip(body, bases)):
        gap = NG if i == 0 else G
        top = prev_base + gap + b.cap                          # this line's baseline
        y = round(top - base); x = round(Wc/2 - (b.x0 + b.x1)/2); WD.paste(C, b.m, x, y); at.append((x, y)); prev_base = top
    # the comma's clearance: DISCO's ink against OCCASIONALLY's ink
    d_mask = np.zeros_like(C, bool); h, w = body[2].m.shape; d_mask[at[2][1]:at[2][1]+h, at[2][0]:at[2][0]+w] = body[2].m > 100
    o_mask = np.zeros_like(C, bool); h, w = body[3].m.shape; o_mask[at[3][1]:at[3][1]+h, at[3][0]:at[3][0]+w] = body[3].m > 100
    clear = edt(~d_mask)[o_mask].min()
    M.sparkles(C, body[2], at[2]); im = M.finish(C)
    return im, clear, body[3].cap

if __name__ == '__main__':
    cells = []
    G = 62                                                     # ~2.5 points on a 375 phone
    for NG_k, lab in ((1.0, 'name gap = line gap'), (1.5, 'name gap 1.5 x'), (2.0, 'name gap 2 x')):
        im, clear, oc = build(G, round(NG_k*G)); g_pt = G*APP/im.width/3; n_pt = NG_k*G*APP/im.width/3
        print(f'{lab}: line gap {G} px ({g_pt:.1f} pt on the phone), name gap {round(NG_k*G)} px ({n_pt:.1f} pt); comma clears OCCASIONALLY by {clear:.0f} px ({clear/oc:.2f} of its cap height)')
        im.save(os.path.join(S.OUT, f'even_{int(NG_k*10)}.png')); cells.append((f'Even lines, {lab}', im))
    B.sheet(cells, os.path.join(KIT, 'review/27 Tee even spacing.jpg'), cols=3, cw=720, ch=700)
