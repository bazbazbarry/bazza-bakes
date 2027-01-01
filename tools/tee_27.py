"""#27 Barry Styles: the tee print, set flat at print size, then checked at the size it shows in the app.

Words: the album title exactly as he punctuates it (Kiss All The Time. Disco, Occasionally.: a full stop after Time, a comma
after Disco, a full stop to end), with Kiss swapped for Knead, under his name swapped for BARRY STYLES, arched like a tour tee.
He explains the title as taking a break from kissing to disco; Bazza is taking a break from kneading to disco.

Type: the app's own Fraunces at its designed Soft Black setting (opsz 144, wght 900, SOFT 100), the 70s disco cut already in
the brand. Nothing redrawn, stretched or condensed: sizes, tracking on the small arched name, and placement only.

Spacing by eye, measured in ink: the white between two blocks is k x their mean cap height (the same gap under big type
looks tighter than under small), measured nearest ink to nearest ink, so an arch's dropped ends, a comma's tail or a hung
full stop all count. Closing full stops and commas hang past the measure so the letters line up.

Usage: python3 tools/tee_27.py [A|B]  -> review/27 Tee print options.jpg; the chosen one to library/props/Barry Styles tee (print).png
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import distance_transform_edt as edt
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAVY = (22, 34, 71); BLACK = os.path.join(KIT, 'tools/Fraunces-SoftBlack.ttf'); HANG = '.,'
W = 1600                                                      # the letters' measure

def font(px): return ImageFont.truetype(BLACK, round(px))
def cap(px): return -font(px).getbbox('H', anchor='ls')[1]
def core(t): return t.rstrip(HANG) or t
def fit(t, width, ref=1000):
    b = font(ref).getbbox(core(t), anchor='ls'); return ref * width / (b[2] - b[0])

class Block:
    """an alpha mask, where its letters (not its hung punctuation) start and end, and its cap height"""
    def __init__(self, m, x0, x1, c): self.m, self.x0, self.x1, self.cap = m, x0, x1, c

def line(t, px):
    f = font(px); cb = f.getbbox(core(t), anchor='ls'); fb = f.getbbox(t, anchor='ls'); pad = 20
    L = Image.new('L', (fb[2] - cb[0] + 2*pad, fb[3] - fb[1] + 2*pad), 0)
    ImageDraw.Draw(L).text((pad - cb[0], pad - fb[1]), t, font=f, fill=255, anchor='ls')
    return Block(np.array(L), pad, pad + cb[2] - cb[0], cap(px))

def arch(t, track, chord, rise):
    """the name on a gentle upward arc, like a tour tee: it spans `chord`, its middle sits `rise` x chord above its ends,
    each letter upright to the curve; advances from the font (its kerning kept) plus tracking, and the size is whatever
    fills that arc"""
    sag = rise*chord; R = (chord*chord/4 + sag*sag)/(2*sag); total = 2*R*math.asin(chord/(2*R))
    f1 = font(1000); base = f1.getlength(t) + track*1000*(len(t) - 1); px = 1000*total/base
    f = font(px); tr = track*px
    left = [f.getlength(t[:i]) + tr*i for i in range(len(t))]
    mids = [left[i] + f.getlength(t[i])/2 for i in range(len(t))]
    S = round(chord + 4*px); Hc = round(sag + 3*px)
    canvas = np.zeros((Hc, S), np.uint8); cx, cy = S/2, 1.5*px + R
    for c, m in zip(t, mids):
        if c == ' ': continue
        a = (m - total/2)/R; T = round(px*1.8)
        g = Image.new('L', (T, T), 0); ImageDraw.Draw(g).text((T/2, T/2), c, font=f, fill=255, anchor='ms')
        g = np.array(g.rotate(-math.degrees(a), resample=Image.BICUBIC))
        x = round(cx + R*math.sin(a) - T/2); y = round(cy - R*math.cos(a) - T/2)
        np.maximum(canvas[y:y+T, x:x+T], g, out=canvas[y:y+T, x:x+T])
    ys, xs = np.where(canvas > 60); m = np.pad(canvas[ys.min():ys.max()+1, xs.min():xs.max()+1], 20)
    return Block(m, 20, m.shape[1] - 20, cap(px))

def sparkle(r):
    """the scene's four-point sparkle, in the print's navy"""
    S = round(2.2*r); L = Image.new('L', (S, S), 0); x = y = S/2
    ImageDraw.Draw(L).polygon([(x, y-r), (x+r*0.2, y-r*0.2), (x+r, y), (x+r*0.2, y+r*0.2), (x, y+r), (x-r*0.2, y+r*0.2),
                               (x-r, y), (x-r*0.2, y-r*0.2)], fill=255)
    return np.array(L)

def compose(blocks, k=0.33):
    """stack blocks centred on their letters, each dropped until its nearest ink to everything above is k x mean cap;
    returns the mask and where each block landed"""
    Wc = W + 800; canvas = np.zeros((6000, Wc), np.uint8); bottom = 0; prev = None; gaps = []; at = []
    for b in blocks:
        h, w = b.m.shape; x = round(Wc/2 - (b.x0 + b.x1)/2); ys, xs = np.where(b.m > 100)
        if prev is None: yy = 0
        else:
            target = k*(prev.cap + b.cap)/2; dist = edt(canvas < 100); yy = max(0, bottom - h)
            while True:
                d = dist[ys + yy, xs + x].min()
                if d >= target: break
                yy += 2
            gaps.append(round(d))
        np.maximum(canvas[yy:yy+h, x:x+w], b.m, out=canvas[yy:yy+h, x:x+w]); bottom = max(bottom, yy + h); prev = b; at.append((x, yy))
    return canvas, gaps, at

def build(option):
    if option == 'A':   # recommended: the two swapped words lead (BARRY, KNEAD); his second sentence quieter, the break
        big, mid, small = fit('KNEAD', W), fit('ALL THE TIME.', W), fit('OCCASIONALLY.', W)
        body = [line('KNEAD', big), line('ALL THE TIME.', mid), line('DISCO,', small), line('OCCASIONALLY.', small)]; di = 3
    else:               # DISCO huge: the scene's moment shouts, the pun reads second
        body = [line(t, fit(t, W)) for t in ('KNEAD ALL', 'THE TIME.', 'DISCO,', 'OCCASIONALLY.')]; di = 3
    # the name: tracked caps on a gentle arc over the stack, narrower than the measure so the stack's shoulders frame it
    name = arch('BARRY STYLES', 0.14, 0.8*W, 0.1)
    blocks = [name] + body; m, gaps, at = compose(blocks)
    # two sparkles by DISCO (the scene's own), in the open corners beside it, sized to its cap height, kept clear of all ink
    D = blocks[di]; x, y = at[di]; c = D.cap; dist = edt(m < 100)
    for (sx, sy, r) in ((x + D.x0 - 0.55*c, y + 20 + 0.42*c, 0.4*c), (x + D.x1 + 0.72*c, y + 20 + 0.26*c, 0.28*c)):
        s = sparkle(r); h, w = s.shape; X, Y = round(sx - w/2), round(sy - h/2)
        ys, xs = np.where(s > 100)
        while dist[ys + Y, xs + X].min() < 0.22*c: X += -2 if sx < x + D.x0 else 2
        np.maximum(m[Y:Y+h, X:X+w], s, out=m[Y:Y+h, X:X+w])
    ys, xs = np.where(m > 60); m = m[ys.min():ys.max()+1, xs.min():xs.max()+1]
    im = Image.new('RGBA', (m.shape[1], m.shape[0]), NAVY + (0,)); im.putalpha(Image.fromarray(m))
    return im, gaps, [round(b.cap) for b in blocks]

if __name__ == '__main__':
    pick = sys.argv[1] if len(sys.argv) > 1 else 'A'
    res = {o: build(o) for o in 'AB'}
    for o, (im, gaps, caps) in res.items(): print(o, 'caps', caps, 'ink gaps', gaps, 'size', im.size)
    APP = round(0.78/0.82*69*3)                                # print width on a 375 phone at 3x (0.78 head units wide)
    lab = ImageFont.truetype(os.path.join(KIT, 'tools/Fraunces-Bold.ttf'), 34)
    out = Image.new('RGB', (1700, 1800), (255, 255, 255)); d = ImageDraw.Draw(out)
    for i, o in enumerate('AB'):
        im = res[o][0]; x = 40 + i*830
        d.text((x, 30), {'A': 'A  KNEAD leads (recommended)', 'B': 'B  DISCO leads'}[o], font=lab, fill=(0, 0, 0))
        f = im.copy(); f.thumbnail((760, 1000)); out.paste(f, (x, 100), f)
        s = APP/im.width; ph = im.resize((APP, round(im.height*s)), Image.LANCZOS)
        d.text((x, 1160), 'On a 375 phone, device pixels, then x2', font=lab, fill=(0, 0, 0))
        out.paste(ph, (x, 1220), ph); big = ph.resize((ph.width*2, ph.height*2), Image.NEAREST); out.paste(big, (x + 260, 1220), big)
    out.save(os.path.join(KIT, 'review/27 Tee print options.jpg'), quality=92)
    res[pick][0].save(os.path.join(KIT, 'library/props/Barry Styles tee (print).png')); print('saved', pick)
