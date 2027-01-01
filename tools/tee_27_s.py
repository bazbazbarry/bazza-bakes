"""#27 Barry Styles: the type block (no loaf) with BARRY STYLES on a straight line above KNEAD, set several ways.
Same rules as tee_27.py. Usage: python3 tools/tee_27_s.py -> review/27 B straight name.jpg, library/props/tee_27/s/S<n>.png
"""
import os, math
import numpy as np
from PIL import Image, ImageDraw
import tee_27 as T, tee_27_more as M, tee_27_wide as WD, tee_27_b as B
KIT = T.KIT; W = T.W; OUT = os.path.join(M.OUT, 's'); os.makedirs(OUT, exist_ok=True)

def tracked(text, px, track):
    """a word set letter by letter with even tracking, advances from the font"""
    f = T.font(px); L = Image.new('L', (round(len(text)*px*1.6) + 400, round(3*px)), 0); d = ImageDraw.Draw(L); x = 200
    for c in text: d.text((x, 2*px), c, font=f, fill=255, anchor='ls'); x += f.getlength(c) + track*px
    m = np.array(L); ys, xs = np.where(m > 60); top = round(2*px - T.cap(px))
    return m[:, xs.min():xs.max()+1], round(2*px)             # full height kept so words share a baseline

def row(items, width, track=0.16, gap=0.7):
    """items: words and symbol masks in one line, on one baseline, the whole row fitted to `width`.
    symbols sit centred on the cap height; gap is the white either side of a symbol, as a fraction of cap height"""
    def build(px):
        c = T.cap(px); parts = []
        for it in items:
            if isinstance(it, str): m, base = tracked(it, px, track); parts.append(('w', m, base))
            else: s = it(c); parts.append(('s', s, None))
        H = round(3*px); R = np.zeros((H, 20000), np.uint8); x = 0; base = round(2*px)
        for i, (k, m, b) in enumerate(parts):
            if k == 's':
                x += round(gap*c); WD.paste(R, m, x, round(base - c/2 - m.shape[0]/2)); x += m.shape[1] + round(gap*c)
            else:
                if i and parts[i-1][0] == 'w': x += round(0.78*c + track*px)      # a word space that holds up against the tracking
                WD.paste(R, m, x, 0); x += m.shape[1]
        ys, xs = np.where(R > 60); return R[ys.min():ys.max()+1, xs.min():xs.max()+1], c
    m, c = build(200); px = 200*width/m.shape[1]; m, c = build(px)
    return T.Block(np.pad(m, 20), 20, 20 + m.shape[1], c)

def rules_row(text, width_text, rule_w, track=0.2):
    """the name between two fine rules, the rules on its cap-height middle"""
    nb = row([text], width_text, track); c = nb.cap; h, w = nb.m.shape; lw = max(4, round(0.09*c)); g = round(0.7*c)
    R = np.zeros((h, w + 2*(rule_w + g)), np.uint8); WD.paste(R, nb.m, rule_w + g, 0); y = round(20 + c/2)
    R[y - lw//2:y + lw - lw//2, 20:20 + rule_w] = 255; R[y - lw//2:y + lw - lw//2, rule_w + g + w + g - 20:rule_w + g + w + g - 20 + rule_w] = 255
    return T.Block(R, 20, R.shape[1] - 20, c)

spark = lambda r: (lambda c: T.sparkle(r*c))
heart = lambda r: (lambda c: WD.heart(r*c))
def loaf_icon(c):
    m = WD.hero(0, 2.0*c); return m

def stack(name_block):
    body = M.body(); blocks = [name_block] + body; m, g, at = T.compose(blocks); M.sparkles(m, blocks[3], at[3]); return M.finish(m)

if __name__ == '__main__':
    cells = [
        ('S1  small, tracked, centred', stack(row(['BARRY', 'STYLES'], 0.62*W, 0.2))),
        ('S2  full width, over KNEAD', stack(row(['BARRY', 'STYLES'], W, 0.12))),
        ('S3  a sparkle between the words', stack(row(['BARRY', spark(0.62), 'STYLES'], 0.72*W, 0.2))),
        ('S4  the hero loaf between them', stack(row(['BARRY', loaf_icon, 'STYLES'], 0.8*W, 0.2, gap=0.45))),
        ('S5  a heart between them (his motif)', stack(row(['BARRY', heart(0.5), 'STYLES'], 0.72*W, 0.2))),
        ('S6  sparkles either side', stack(row([spark(0.62), 'BARRY', 'STYLES', spark(0.62)], 0.8*W, 0.2))),
        ('S7  between fine rules', stack(rules_row('BARRY STYLES', 0.56*W, round(0.14*W)))),
        ('S8  sparkles between and either side', stack(row([spark(0.45), 'BARRY', spark(0.62), 'STYLES', spark(0.45)], 0.9*W, 0.18, gap=0.55))),
    ]
    for i, (t, im) in enumerate(cells): im.save(os.path.join(OUT, f'S{i+1}.png'))
    B.sheet(cells, os.path.join(KIT, 'review/27 B straight name.jpg'), cols=4, cw=720, ch=760)
