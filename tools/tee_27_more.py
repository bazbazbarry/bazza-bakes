"""#27 Barry Styles: more directions for the tee print, all built on A (BARRY arched, KNEAD leads, his punctuation),
each checked at phone size. Same rules as tee_27.py: Fraunces Soft Black as drawn, ink-measured spacing, hung punctuation.

  A  the agreed base
  B  the disco loaf: a boule with a grid score, hung on a cord like the mirror ball above him, under a taller arch
  C  70s arches: KNEAD on its own arc under the name, the pair nested like a 70s album logo
  D  the disco drop line: KNEAD with an offset outline behind it, the 70s shop-sign trick in one colour
  E  C and D together
  F  B, C and D together

Usage: python3 tools/tee_27_more.py  -> review/27 Tee print directions.jpg and library/props/tee_27/<X>.png
"""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import distance_transform_edt as edt
import tee_27 as T
KIT = T.KIT; W = T.W; OUT = os.path.join(KIT, 'library/props/tee_27'); os.makedirs(OUT, exist_ok=True)

def body(dl=False):
    big, mid, small = T.fit('KNEAD', W), T.fit('ALL THE TIME.', W), T.fit('OCCASIONALLY.', W)
    return [T.line('KNEAD', big), T.line('ALL THE TIME.', mid), T.line('DISCO,', small), T.line('OCCASIONALLY.', small)]

def sparkles(m, blk, pos, sizes=(0.4, 0.28)):
    x, y = pos; c = blk.cap; dist = edt(m < 100)
    for (sx, sy, r) in ((x + blk.x0 - 0.55*c, y + 20 + 0.42*c, sizes[0]*c), (x + blk.x1 + 0.72*c, y + 20 + 0.26*c, sizes[1]*c)):
        s = T.sparkle(r); h, w = s.shape; X, Y = round(sx - w/2), round(sy - h/2); ys, xs = np.where(s > 100)
        while dist[ys + Y, xs + X].min() < 0.22*c: X += -2 if sx < x + blk.x0 else 2
        np.maximum(m[Y:Y+h, X:X+w], s, out=m[Y:Y+h, X:X+w])

def finish(m):
    ys, xs = np.where(m > 60); m = m[ys.min():ys.max()+1, xs.min():xs.max()+1]
    im = Image.new('RGBA', (m.shape[1], m.shape[0]), T.NAVY + (0,)); im.putalpha(Image.fromarray(m)); return im

def disco_loaf_drawn(r):
    """a round sourdough boule sitting on its flat base, scored in a diamond grid (a real sourdough score) whose facets
    double as a mirror ball's; hung from a little loop on a cord; line weight matched to the small type's stems"""
    S = 8; R = r*S; w = round(2.5*R); h = round(2.9*R); cx = w/2; base = h - 0.12*R; top = base - 1.5*R
    L = Image.new('L', (w, h), 0); d = ImageDraw.Draw(L); lw = round(0.1*R); sl = round(0.07*R)
    pts = []                                                   # dome: a superellipse top half, a flat base with rounded heels
    for i in range(121):
        t = math.pi*i/120; c, sn = math.cos(t), math.sin(t)
        x = cx + 1.1*R*math.copysign(abs(c)**0.8, c); y = base - 0.25*R - 1.25*R*(sn**0.9)
        pts.append((x, y))
    heel = 0.25*R
    pts += [(cx - 1.1*R, base - heel*0.4), (cx - 1.0*R, base), (cx + 1.0*R, base), (cx + 1.1*R, base - heel*0.4)]
    pts = pts[:121] + [(cx - 1.1*R + 0.02*R, base - heel*0.3), (cx - 0.96*R, base), (cx + 0.96*R, base), (cx + 1.1*R - 0.02*R, base - heel*0.3)]
    pts = list(reversed(pts[:121])) + pts[121:][::-1] if False else pts
    poly = pts[:121] + [pts[124], pts[123], pts[122], pts[121]]
    d.polygon(poly, outline=None); d.line(poly + [poly[0]], fill=255, width=lw, joint='curve')
    # the score: a diamond grid inside the dome, stopping short of the base like a real score
    clip = Image.new('L', (w, h), 0); cd = ImageDraw.Draw(clip)
    cd.ellipse((cx - 0.88*R, top + 0.12*R, cx + 0.88*R, base - 0.2*R), fill=255)
    g = Image.new('L', (w, h), 0); gd = ImageDraw.Draw(g); step = 0.36*R
    for k in range(-8, 9):
        o = k*step; gd.line((cx + o - 2*R, top - 0.5*R, cx + o + 2*R, top + 3.5*R), fill=255, width=sl)
        gd.line((cx + o + 2*R, top - 0.5*R, cx + o - 2*R, top + 3.5*R), fill=255, width=sl)
    g = np.minimum(np.array(g), np.array(clip))
    L = Image.fromarray(np.maximum(np.array(L), g).astype(np.uint8)); d = ImageDraw.Draw(L)
    tp = min(p[1] for p in poly)
    d.ellipse((cx - 0.12*R, tp - 0.3*R, cx + 0.12*R, tp + 0.02*R), outline=255, width=lw)         # the hanger loop
    d.line((cx, 0, cx, tp - 0.3*R), fill=255, width=round(0.055*R))                                 # its cord
    for (sx, sy, sr) in ((cx + 1.35*R, tp + 0.35*R, 0.2*R), (cx - 1.3*R, tp + 0.95*R, 0.14*R)):     # two glints off it
        gd2 = ImageDraw.Draw(L); q = sr
        gd2.polygon([(sx, sy-q), (sx+q*0.2, sy-q*0.2), (sx+q, sy), (sx+q*0.2, sy+q*0.2), (sx, sy+q), (sx-q*0.2, sy+q*0.2), (sx-q, sy), (sx-q*0.2, sy-q*0.2)], fill=255)
    W2 = round(3.3*R); L2 = Image.new('L', (W2, h), 0); L2.paste(L, ((W2 - w)//2, 0))
    return np.array(L2.resize((W2//S, h//S), Image.LANCZOS))

def disco_loaf(width):
    """the approved hero loaf (Final props 6, item 0, lifted off its rack) as one-colour line art, its lines thickened a
    touch to survive phone size, hung from a loop and cord at the top of its ear like the mirror ball, with two glints"""
    from scipy import ndimage as nd
    im = Image.open(os.path.join(KIT, 'library/props/Final props 6 Hero loaf.jpg')).convert('RGB').crop((150, 476, 820, 880))
    a = np.array(im).astype(int); green = (a[..., 1] > 170) & (a[..., 0] < 140) & (a[..., 2] < 140); ink = a.max(2) < 150
    lab, n = nd.label(~green & ~ink); sizes = nd.sum(~green & ~ink, lab, range(1, n+1))
    cover = np.isin(lab, [i+1 for i, v in enumerate(sizes) if v > 3000])
    region = nd.binary_dilation(nd.binary_fill_holes(nd.binary_dilation(cover, iterations=6)), iterations=2)
    m = ink & region; m[372:] = False; m = nd.binary_dilation(m, iterations=3)
    ys, xs = np.where(m); m = m[ys.min():ys.max()+1, xs.min():xs.max()+1]
    k = width/m.shape[1]; L = Image.fromarray((m*255).astype(np.uint8)).resize((round(m.shape[1]*k), round(m.shape[0]*k)), Image.LANCZOS)
    ear = np.argmax(np.array(L)[:6].max(0) > 100)            # the ear's tip: where the top rows first have ink
    ear_x = ear + (np.where(np.array(L)[:6].max(0) > 100)[0].max() - ear)/2
    cordh = round(0.55*L.height); lw = max(4, round(0.022*width))
    C = Image.new('L', (round(width*1.5), L.height + cordh), 0); ox = round(width*0.25); C.paste(L, (ox, cordh))
    d = ImageDraw.Draw(C); ex = ox + ear_x; lr = 0.045*width
    d.ellipse((ex - lr, cordh - 2*lr, ex + lr, cordh + 0.2*lr), outline=255, width=lw)      # the hanger loop
    d.line((ex, 0, ex, cordh - 2*lr), fill=255, width=round(lw*0.8))                        # its cord
    for (sx, sy, q) in ((ox + 1.08*width, cordh + 0.2*L.height, 0.075*width), (ox - 0.1*width, cordh + 0.62*L.height, 0.055*width)):
        d.polygon([(sx, sy-q), (sx+q*0.2, sy-q*0.2), (sx+q, sy), (sx+q*0.2, sy+q*0.2), (sx, sy+q), (sx-q*0.2, sy+q*0.2), (sx-q, sy), (sx-q*0.2, sy-q*0.2)], fill=255)
    return np.array(C)

def drop_line(blk, off=0.07, gap=0.025, stroke=0.03):
    """an outline copy of the word set down and right behind it, with a clean gap where it passes behind the letters"""
    m = blk.m > 100; c = blk.cap; o = round(off*c); pad = o + 10
    M = np.pad(m, pad); S = np.roll(np.roll(M, o, 0), o, 1)
    inside = edt(S); outside = edt(~S)
    ring = (inside > 0) & (inside <= stroke*c)
    keep = edt(~M) > gap*c
    out = ((ring & keep) | M).astype(np.uint8)*255
    return T.Block(out, blk.x0 + pad, blk.x1 + pad, blk.cap)

def build(o):
    name = T.arch('BARRY STYLES', 0.14, 0.8*W, 0.1); b = body()
    if o == 'A':
        blocks = [name] + b; di = 3
    elif o == 'B':
        name = T.arch('BARRY STYLES', 0.14, 0.86*W, 0.2)
        lm = disco_loaf(0.34*W); loaf = T.Block(np.pad(lm, 20), 20, 20 + lm.shape[1], 0.5*b[1].cap)
        blocks = [name, loaf] + b; di = 4
    elif o == 'C':
        knead = T.arch('KNEAD', 0.02, W, 0.07)
        name = T.arch('BARRY STYLES', 0.14, 0.8*W, 0.13)
        blocks = [name, knead] + b[1:]; di = 3
    elif o == 'D':
        blocks = [name, drop_line(b[0])] + b[1:]; di = 3
    elif o == 'F':                                             # F: the disco loaf over the arched, drop-lined KNEAD
        name = T.arch('BARRY STYLES', 0.14, 0.86*W, 0.2); lm = disco_loaf(0.34*W)
        loaf = T.Block(np.pad(lm, 20), 20, 20 + lm.shape[1], 0.5*b[1].cap)
        blocks = [name, loaf, drop_line(T.arch('KNEAD', 0.02, W, 0.07))] + b[1:]; di = 4
    else:                                                      # E: C and D together, the arched KNEAD with its drop line
        knead = drop_line(T.arch('KNEAD', 0.02, W, 0.07)); name = T.arch('BARRY STYLES', 0.14, 0.8*W, 0.13)
        blocks = [name, knead] + b[1:]; di = 3
    m, gaps, at = T.compose(blocks)
    if o == 'B':                                               # the loaf hangs inside the arch: lift it into the arch's hollow
        pass
    sparkles(m, blocks[di], at[di]); im = finish(m); im.save(os.path.join(OUT, f'{o}.png')); return im, gaps

if __name__ == '__main__':
    res = {o: build(o) for o in 'ABCDEF'}
    for o, (im, g) in res.items(): print(o, im.size, 'gaps', g)
    APP = round(0.78/0.82*69*3); lab = ImageFont.truetype(os.path.join(KIT, 'tools/Fraunces-Bold.ttf'), 32)
    names = {'A': 'A  base', 'B': 'B  the disco loaf', 'C': 'C  70s arches', 'D': 'D  disco drop line', 'E': 'E  arches and drop line', 'F': 'F  the disco loaf, arches, drop line'}
    cw = 820; out = Image.new('RGB', (2*cw + 40, 3*900 + 60), (255, 255, 255)); d = ImageDraw.Draw(out)
    for i, o in enumerate('ABCDEF'):
        im = res[o][0]; x = 30 + (i % 2)*cw; y = 20 + (i//2)*900
        d.text((x, y), names[o], font=lab, fill=(0, 0, 0))
        f = im.copy(); f.thumbnail((470, 780)); out.paste(f, (x, y + 60), f)
        s = APP/im.width; ph = im.resize((APP, round(im.height*s)), Image.LANCZOS); out.paste(ph, (x + 520, y + 60), ph)
        d.text((x + 520, y + 60 + ph.height + 10), 'phone size', font=ImageFont.truetype(os.path.join(KIT, 'tools/Fraunces-Bold.ttf'), 22), fill=(120, 120, 120))
    out.save(os.path.join(KIT, 'review/27 Tee print directions.jpg'), quality=92)
