"""#27 Barry Styles: far-and-wide tee print directions across Harry's work, each with a bread twist, checked at phone size.

The album cover (designed by Braulio Amado) has deliberately DIY type that wraps around a circle and a square under a disco
ball; we take that idea (text wrapping round shapes), not its artwork. Song and album puns come from his catalogue.
Same rules as tee_27.py: the app's Fraunces (Soft Black) as drawn, ink-measured gaps, hung punctuation, the approved hero loaf
and Kilner jar as the only pictures, the scene's four-point sparkle as the only symbol (plus a heart for TPWK).

Usage: python3 tools/tee_27_wide.py  -> review/27 Tee print far and wide.jpg, library/props/tee_27/wide_<n>.png
"""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
from scipy.ndimage import distance_transform_edt as edt
import tee_27 as T
import tee_27_more as M
KIT = T.KIT; W = T.W; NAVY = T.NAVY; OUT = M.OUT
PINK = (226, 86, 104); GREEN = (46, 122, 84)

def lineart(m, width, thick=3):
    m = nd.binary_dilation(m, iterations=thick); ys, xs = np.where(m); m = m[ys.min():ys.max()+1, xs.min():xs.max()+1]
    k = width/m.shape[1]
    return np.array(Image.fromarray((m*255).astype(np.uint8)).resize((round(m.shape[1]*k), round(m.shape[0]*k)), Image.LANCZOS))

def hero(item, width):
    """an approved hero loaf view as one-colour line art: 0 whole on its rack (rack removed), 3 the halved loaf"""
    boxes = {0: (150, 476, 820, 880), 3: (2181, 564, 2912, 936)}
    im = Image.open(os.path.join(KIT, 'library/props/Final props 6 Hero loaf.jpg')).convert('RGB').crop(boxes[item])
    a = np.array(im).astype(int); green = (a[..., 1] > 170) & (a[..., 0] < 140) & (a[..., 2] < 140); ink = a.max(2) < 150
    lab, n = nd.label(~green & ~ink); sizes = nd.sum(~green & ~ink, lab, range(1, n+1))
    cover = np.isin(lab, [i+1 for i, v in enumerate(sizes) if v > 3000])
    region = nd.binary_dilation(nd.binary_fill_holes(nd.binary_dilation(cover, iterations=6)), iterations=2)
    m = ink & region
    if item == 0: m[372:] = False
    else: m[int(m.shape[0]*0.93):] = False
    return lineart(m, width)

def kilner(width):
    a = np.array(Image.open(os.path.join(KIT, 'library/props/Master Kilner jar.png')).convert('RGBA')).astype(int)
    m = (a[..., 3] > 128) & (a[..., :3].max(2) < 150)
    m = np.array(Image.fromarray((m*255).astype(np.uint8)).resize((a.shape[1]*4, a.shape[0]*4), Image.LANCZOS)) > 110
    return lineart(m, width, thick=2)

def blk(m, c): return T.Block(np.pad(m, 20), 20, 20 + m.shape[1], c)

def heart(r):
    S = round(2.4*r); L = Image.new('L', (S, S), 0); d = ImageDraw.Draw(L); cx, cy = S/2, S/2
    pts = [(cx + r*16*math.sin(t)**3/17, cy - r*(13*math.cos(t) - 5*math.cos(2*t) - 2*math.cos(3*t) - math.cos(4*t))/17) for t in np.linspace(0, 2*math.pi, 200)]
    d.polygon(pts, fill=255); return np.array(L)

def on_path(text, px, path, track=0.08, start=0.0):
    """letters set along a closed path (list of points), upright to it, kerning from the font, evenly tracked"""
    f = T.font(px); seg = [(path[i], path[(i+1) % len(path)]) for i in range(len(path))]
    lens = [math.dist(a, b) for a, b in seg]; P = sum(lens)
    def at(s):
        s %= P
        for (a, b), l in zip(seg, lens):
            if s <= l: t = s/l; return (a[0] + (b[0]-a[0])*t, a[1] + (b[1]-a[1])*t), math.atan2(b[1]-a[1], b[0]-a[0])
            s -= l
    xs = [p[0] for p in path]; ys = [p[1] for p in path]; pad = round(2*px)
    S = (round(max(xs) - min(xs)) + 2*pad, round(max(ys) - min(ys)) + 2*pad); ox, oy = pad - min(xs), pad - min(ys)
    canvas = np.zeros((S[1], S[0]), np.uint8); adv = 0.0
    for c in text:
        w = f.getlength(c); (x, y), ang = at(start + adv + w/2); adv += w + track*px
        if c == ' ': continue
        TT = round(px*1.8); g = Image.new('L', (TT, TT), 0); ImageDraw.Draw(g).text((TT/2, TT/2 + 0.36*px), c, font=f, fill=255, anchor='ms')
        g = np.array(g.rotate(-math.degrees(ang), resample=Image.BICUBIC)); X = round(x + ox - TT/2); Y = round(y + oy - TT/2)
        paste(canvas, g, X, Y)
    return canvas, adv, P, (ox, oy)

def paste(canvas, m, x, y):
    """max-paste a mask, clipped to the canvas"""
    H, Wd = canvas.shape; h, w = m.shape; x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, Wd), min(y + h, H)
    if x1 <= x0 or y1 <= y0: return
    np.maximum(canvas[y0:y1, x0:x1], m[y0-y:y1-y, x0-x:x1-x], out=canvas[y0:y1, x0:x1])

def fill_path_px(text, path, track):
    """the size at which the text (with tracking) runs exactly once round the path"""
    f1 = T.font(1000); base = sum(f1.getlength(c) for c in text) + track*1000*len(text)
    P = sum(math.dist(path[i], path[(i+1) % len(path)]) for i in range(len(path))); return 1000*P/base

def circle_pts(cx, cy, r, n=720, start=-math.pi/2):
    return [(cx + r*math.cos(start + 2*math.pi*i/n), cy + r*math.sin(start + 2*math.pi*i/n)) for i in range(n)]

# ---------------------------------------------------------------- the directions
def d1_wrap():
    """cover idea: the title wraps around a square and a circle. DISCO, OCCASIONALLY. runs once along each side of the square,
    reading round it, a sparkle at each corner; KNEAD ALL THE TIME. twice round the circle; the hung hero loaf in the middle"""
    S = 1500; C = np.zeros((S + 1400, S + 1400), np.uint8); o = 700; t = 'DISCO, OCCASIONALLY.'
    side = T.line(t, T.fit(t, 0.8*S)); c = side.cap; m = side.m; h, w = m.shape
    inset = 0.5*c
    for k in range(4):                                       # top, right, bottom, left: each side rotated a further 90 deg
        r = np.rot90(m, -k); rh, rw = r.shape
        if k == 0: paste(C, r, round(o + S/2 - w/2), round(o - h/2))
        if k == 1: paste(C, r, round(o + S - rw/2), round(o + S/2 - rh/2))
        if k == 2: paste(C, r, round(o + S/2 - w/2), round(o + S - h/2))
        if k == 3: paste(C, r, round(o - rw/2), round(o + S/2 - rh/2))
    for (x, y) in ((o, o), (o + S, o), (o + S, o + S), (o, o + S)):
        sp = T.sparkle(0.55*c); sh = sp.shape[0]; paste(C, sp, round(x - sh/2), round(y - sh/2))
    r = 0.33*S; cp = circle_pts(o + S/2, o + S/2, r); t2 = 'KNEAD ALL THE TIME. KNEAD ALL THE TIME. '
    px2 = fill_path_px(t2, cp, 0.06); m2, *_ = on_path(t2, px2, cp, 0.06); paste(C, m2, round(o + S/2 - r - 2*px2), round(o + S/2 - r - 2*px2))
    lo = M.disco_loaf(0.3*S); h, w = lo.shape; paste(C, lo, round(o + S/2 - w/2), round(o + S/2 - h*0.55))
    ys, xs = np.where(C > 60); C = C[ys.min():ys.max()+1, xs.min():xs.max()+1]
    name = T.arch('BARRY STYLES', 0.14, 0.7*W, 0.1)
    m, gaps, at = T.compose([name, T.Block(np.pad(C, 20), 20, 20 + C.shape[1], c)]); return m

def d2_feed():
    """the verb swap: the starter's job, FEED, leads; the Kilner jar hung like the mirror ball"""
    big, mid, small = T.fit('FEED', 0.86*W), T.fit('ALL THE TIME.', W), T.fit('OCCASIONALLY.', W)
    jar = kilner(0.2*W); cord = np.zeros((round(0.3*jar.shape[0]), jar.shape[1]), np.uint8); cord[:, jar.shape[1]//2 - 5: jar.shape[1]//2 + 5] = 255
    jar = np.vstack([cord, jar])
    blocks = [T.arch('BARRY STYLES', 0.14, 0.86*W, 0.2), blk(jar, 0.5*T.cap(mid)), T.line('FEED', big), T.line('ALL THE TIME.', mid),
              T.line('DISCO,', small), T.line('OCCASIONALLY.', small)]
    m, g, at = T.compose(blocks); M.sparkles(m, blocks[4], at[4]); return m

def d3_tour():
    """Love On Tour, as a tour tee: LOAF ON TOUR, the bake steps as the stops"""
    stops = 'MIX \u00b7 FOLD \u00b7 SHAPE \u00b7 PROVE \u00b7 BAKE'
    blocks = [T.arch('BARRY STYLES', 0.14, 0.86*W, 0.16), T.line('LOAF', T.fit('LOAF', 0.9*W)), T.line('ON TOUR', T.fit('ON TOUR', W)),
              blk(hero(0, 0.3*W), 0.5*T.cap(T.fit('ON TOUR', W))), T.line(stops, T.fit(stops, W)), T.line('2027', T.fit('2027', 0.26*W))]
    m, g, at = T.compose(blocks); return m

def d4_tdwk():
    """Treat People With Kindness, for dough: TREAT DOUGH WITH KINDNESS., a justified stack with his heart"""
    # WITH and its heart together fill the measure, so the stack stays justified
    with_px = T.fit('WITH', 0.78*W)
    blocks = [T.line('BARRY STYLES', T.fit('BARRY STYLES', 0.5*W))] + [T.line(w, T.fit(w, W)) for w in ('TREAT', 'DOUGH')] + \
             [T.line('WITH', with_px)] + [T.line('KINDNESS.', T.fit('KINDNESS.', W))]
    for bl in blocks[3:4]: bl.x1 = bl.x0 + W                  # centre it as if it were full width: the heart fills the rest
    m, g, at = T.compose(blocks)
    b = blocks[3]; x, y = at[3]; c = b.cap; hm = heart(0.42*c); h, w = hm.shape
    paste(m, hm, round(x + b.x0 + W - w + 0.1*c), round(y + 20 + 0.52*c - h/2)); return m

def d5_house():
    """Harry's House: BARRY'S HOUSE, the type as the house, a roof line over it and the loaf in the window"""
    l1 = T.line('BARRY\u2019S', T.fit('BARRY\u2019S', 0.8*W)); l2 = T.line('HOUSE', T.fit('HOUSE', 0.8*W))
    m, g, at = T.compose([l1, l2], k=0.25); ys, xs = np.where(m > 60); m = m[ys.min():ys.max()+1, xs.min():xs.max()+1]
    h, w = m.shape; pad = round(0.12*w); roof = round(0.38*w); lw = round(0.028*w)
    C = np.zeros((h + roof + 2*pad + 40, w + 2*pad + 40), np.uint8); paste(C, m, pad + 20, roof + pad + 20)
    L = Image.fromarray(C); d = ImageDraw.Draw(L); X0, X1, Y0 = 20, 20 + w + 2*pad, roof + 20; Yb = roof + 20 + h + 2*pad
    d.line([(X0 - lw, Y0 + lw), (20 + (w + 2*pad)/2, 20), (X1 + lw, Y0 + lw)], fill=255, width=lw, joint='curve')
    d.line([(X0, Y0), (X0, Yb), (X1, Yb), (X1, Y0)], fill=255, width=lw, joint='curve')
    C = np.array(L); lo = hero(0, 0.3*w); lh, lw2 = lo.shape; paste(C, lo, round(20 + (w + 2*pad)/2 - lw2/2), round(Y0 - lh - 0.03*w))
    return C

def d6_rose():
    """As It Was: AS IT ROSE, the words climbing and growing like dough on the rise, the name underneath"""
    sizes = [('AS', 0.55), ('IT', 0.8), ('ROSE', 1.6)]; base = T.cap(T.fit('ROSE', 0.62*W))/1.6
    C = np.zeros((3000, W + 1000), np.uint8); x = 60; b0 = 2400; cap_px = T.cap(1000)/1000
    for i, (wd, k) in enumerate(sizes):
        px = k*base/cap_px; b = T.line(wd, px); h, w = b.m.shape
        lift = [0, 0.45, 1.0][i]*base*1.1                     # each word's baseline higher than the last
        paste(C, b.m, x - b.x0, round(b0 - lift - (h - 20 - (b.m.shape[0] - 20 - (h - 40)))) - h + 40); x += (b.x1 - b.x0) + round(0.34*base)
    ys, xs = np.where(C > 60); C = C[ys.min():ys.max()+1, xs.min():xs.max()+1]
    name = T.line('BARRY STYLES', T.fit('BARRY STYLES', 0.46*W)); gap = round(0.5*name.cap)
    out = np.zeros((C.shape[0] + gap + name.m.shape[0], max(C.shape[1], name.m.shape[1]) + 40), np.uint8)
    paste(out, C, 20, 0); paste(out, name.m, round(20 + C.shape[1]/2 - (name.x0 + name.x1)/2), C.shape[0] + gap); return out

def d7_melon():
    """Watermelon Sugar: WATERMELON SOURDOUGH, the halved hero loaf as the slice; in the song's colours"""
    a = T.line('WATERMELON', T.fit('WATERMELON', W)); b = T.line('SOURDOUGH', T.fit('SOURDOUGH', W))
    lo = hero(3, 0.55*W); nm = T.line('BARRY STYLES', T.fit('BARRY STYLES', 0.46*W))
    m, g, at = T.compose([blk(lo, T.cap(T.fit('WATERMELON', W))), a, b, nm])
    return m, at, [lo.shape, a.m.shape, b.m.shape]

def d8_adore():
    """Adore You: A-DOUGH-RE YOU? no: ADOUGH YOU reads badly; so DOUGH YOU LOVE ME NOW?, his own line from the album"""
    ws = ['DOUGH', 'YOU LOVE', 'ME NOW?']; blocks = [T.line(w, T.fit(w, W)) for w in ws]
    blocks = [T.line('BARRY STYLES', T.fit('BARRY STYLES', 0.5*W))] + blocks; m, g, at = T.compose(blocks); return m

def rgba(m, colour=NAVY):
    ys, xs = np.where(m > 60); m = m[ys.min():ys.max()+1, xs.min():xs.max()+1]
    im = Image.new('RGBA', (m.shape[1], m.shape[0]), colour + (0,)); im.putalpha(Image.fromarray(m)); return im

if __name__ == '__main__':
    cells = []
    cells.append(('B  agreed favourite: the disco loaf', Image.open(os.path.join(OUT, 'B.png'))))
    cells.append(('1  the cover\u2019s wrap: circle and square', rgba(d1_wrap())))
    cells.append(('2  FEED all the time (the starter)', rgba(d2_feed())))
    cells.append(('3  LOAF ON TOUR (Love On Tour)', rgba(d3_tour())))
    cells.append(('4  TREAT DOUGH WITH KINDNESS (TPWK)', rgba(d4_tdwk())))
    cells.append(('5  BARRY\u2019S HOUSE (Harry\u2019s House)', rgba(d5_house())))
    cells.append(('6  AS IT ROSE (As It Was)', rgba(d6_rose())))
    m, at, shapes = d7_melon(); mel = rgba(m, PINK)          # the words pink, the slice green: two colours, the song's
    arr = np.array(mel); lo_h = shapes[0][0] + 40; top = at[1][1]
    arr[:top, :, :3] = GREEN; mel = Image.fromarray(arr)
    cells.append(('7  WATERMELON SOURDOUGH (two colours)', mel))
    cells.append(('8  DOUGH YOU LOVE ME NOW? (his lyric)', rgba(d8_adore())))
    for i, (t, im) in enumerate(cells): im.save(os.path.join(OUT, f'wide_{i}.png'))
    APP = round(0.78/0.82*69*3); lab = ImageFont.truetype(os.path.join(KIT, 'tools/Fraunces-Bold.ttf'), 28)
    small = ImageFont.truetype(os.path.join(KIT, 'tools/Fraunces-Bold.ttf'), 20)
    cw, ch = 720, 760; out = Image.new('RGB', (3*cw + 40, 3*ch + 40), (255, 255, 255)); d = ImageDraw.Draw(out)
    for i, (t, im) in enumerate(cells):
        x = 20 + (i % 3)*cw; y = 20 + (i//3)*ch; d.text((x, y), t, font=lab, fill=(0, 0, 0))
        f = im.copy(); f.thumbnail((430, 600)); out.paste(f, (x, y + 50), f)
        s = APP/im.width; ph = im.resize((APP, round(im.height*s)), Image.LANCZOS)
        if ph.height > 600: ph = im.resize((round(im.width*600/im.height*APP/APP), 600), Image.LANCZOS) if False else ph
        out.paste(ph, (x + 460, y + 50), ph); d.text((x + 460, y + 60 + ph.height), 'phone size', font=small, fill=(130, 130, 130))
    out.save(os.path.join(KIT, 'review/27 Tee print far and wide.jpg'), quality=90); print('ok')
