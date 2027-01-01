"""#27 Barry Styles, direction B explored further:
  1. the disco loaf: ways of hanging it so the cord and the swing read, against no loaf at all
  2. BARRY STYLES: treatments other than the arc, over the same KNEAD stack
  3. mock-ups on a white tee

Same rules as tee_27.py. Usage: python3 tools/tee_27_b.py  -> review/27 B loaf.jpg, review/27 B name.jpg, review/27 B tee mockups.jpg
"""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
from scipy.ndimage import distance_transform_edt as edt
import tee_27 as T, tee_27_more as M, tee_27_wide as WD
KIT = T.KIT; W = T.W; OUT = os.path.join(M.OUT, 'b'); os.makedirs(OUT, exist_ok=True)
APP = round(0.78/0.82*69*3)
LAB = lambda n: ImageFont.truetype(os.path.join(KIT, 'tools/Fraunces-Bold.ttf'), n)

def star(r):
    return T.sparkle(r)

def loaf(width, facets=False):
    """the approved hero loaf as line art; with facets, a diamond score across its dome that doubles as mirror-ball facets"""
    m = WD.hero(0, width) > 100
    if facets:
        inside = nd.binary_fill_holes(nd.binary_closing(m, iterations=4)); inner = nd.binary_erosion(inside, iterations=round(0.05*width))
        h, w = m.shape; g = Image.new('L', (w, h), 0); d = ImageDraw.Draw(g); step = 0.13*width; lw = max(3, round(0.012*width))
        for k in range(-12, 13):
            o = k*step; d.line((w/2 + o - h, -10, w/2 + o + h, h + 10), fill=255, width=lw); d.line((w/2 + o + h, -10, w/2 + o - h, h + 10), fill=255, width=lw)
        m = m | ((np.array(g) > 100) & inner)
    return m

def hang(width, angle=0, cord=1.0, facets=False, motion=False, rays=False, top_pad=0):
    """the loaf hung from a pivot at the top: cord (cord x the loaf's height long, drawn at the weight of the small type's
    strokes so it reads), a loop at its ear, the whole swung `angle` degrees about the pivot; optional swing marks and rays.
    returns the mask and the pivot's position in it"""
    L = loaf(width, facets); h, w = L.shape
    top = L[:6].any(0); ear = (np.where(top)[0].min() + np.where(top)[0].max())/2
    cl = round(cord*h); lr = 0.045*width; lw = max(6, round(0.028*width)); cw = max(5, round(0.02*width))
    S = round(2*(cl + h) + 2*width); A = Image.new('L', (S, S), 0); d = ImageDraw.Draw(A)
    px, py = S/2, S/2 - (cl + h)/2 - top_pad            # pivot
    ox = round(px - ear); oy = round(py + cl)
    A.paste(255, (ox, oy), Image.fromarray((L*255).astype(np.uint8)))
    d.line((px, py, px, oy - 2*lr), fill=255, width=cw)
    d.ellipse((px - lr, oy - 2*lr, px + lr, oy + 0.2*lr), outline=255, width=lw)
    if rays:                                              # light thrown off it: short dashes radiating, clear of the loaf
        cx, cy = ox + w/2, oy + h*0.55
        for k in range(12):
            a = 2*math.pi*k/12 + 0.13; r0 = 0.75*w; r1 = 0.92*w
            if -0.35 < math.sin(a) < 0.0 and abs(math.cos(a)) < 0.3: continue
            d.line((cx + r0*math.cos(a), cy + 0.8*r0*math.sin(a), cx + r1*math.cos(a), cy + 0.8*r1*math.sin(a)), fill=255, width=cw)
    gl = ((ox - 0.12*w, oy + 0.3*h, 0.075*w), (ox - 0.06*w, oy + 0.85*h, 0.05*w)) if motion else ((ox + 1.08*w, oy + 0.2*h, 0.075*w), (ox - 0.1*w, oy + 0.62*h, 0.055*w))
    for (sx, sy, q) in gl:   # the glints: on the leading side when it swings, so the swing marks own the trailing side
        d.polygon([(sx, sy-q), (sx+q*0.2, sy-q*0.2), (sx+q, sy), (sx+q*0.2, sy+q*0.2), (sx, sy+q), (sx-q*0.2, sy+q*0.2), (sx-q, sy), (sx-q*0.2, sy-q*0.2)], fill=255)
    A = A.rotate(-angle, center=(px, py), resample=Image.BICUBIC) if angle else A
    d = ImageDraw.Draw(A)
    if motion:                                            # swing marks: three short arcs about the pivot, trailing beside it
        R = cl + 0.55*h; half = math.degrees((0.5*w)/R)       # PIL arcs: degrees clockwise from 3 o'clock; straight down is 90
        lead = 90 + angle; sgn = 1 if angle > 0 else -1
        for k, (dr, span) in enumerate(((-0.18*w, 7), (0, 10), (0.18*w, 7))):
            a0 = lead - sgn*(half + 4); a1 = a0 - sgn*span; lo, hi = sorted((a0, a1)); r = R + dr
            d.arc((px - r, py - r, px + r, py + r), lo, hi, fill=255, width=cw)
    m = np.array(A); ys, xs = np.where(m > 60); y0, x0 = ys.min(), xs.min()
    return m[y0:ys.max()+1, x0:xs.max()+1], (px - x0, py - y0)

def gap_x(block):
    """the x of the word space in an arched or straight name: the ink-free column run nearest the middle"""
    cols = (block.m > 100).any(0); mid = (block.x0 + block.x1)/2; best = None; x = 0
    while x < len(cols):
        if not cols[x]:
            s = x
            while x < len(cols) and not cols[x]: x += 1
            if s > block.x0 and x < block.x1:
                c = (s + x)/2
                if best is None or abs(c - mid) < abs(best - mid): best = c
        x += 1
    return best

def top_with_loaf(name, width=0.34*W, angle=0, cord=1.0, facets=False, motion=False, rays=False, through=False, solid=None):
    """the name, then the hung loaf; with `through`, the cord starts at the top of the print and drops through the name's
    word space, and the loaf swings out from under it"""
    hm, (px, py) = hang(width, angle, cord, facets, motion, rays)
    if not through:
        return [name, T.Block(np.pad(hm, 20), 20, 20 + hm.shape[1], 0.5*name.cap)]
    # lay the name and the loaf on one canvas: the pivot sits above the name's word space
    nh, nw = name.m.shape; g = gap_x(name); solid = (g is None) if solid is None else solid   # a solid name (the bar): hang it from its underside
    if solid: g = (name.x0 + name.x1)/2
    C = np.zeros((nh + hm.shape[0] + 400, max(nw, hm.shape[1]) + 1600), np.uint8)
    nx = 800; WD.paste(C, name.m, nx, 60)
    ys_n = np.where((name.m > 100).any(1))[0]
    lx = round(nx + g - px); ly = round((60 + ys_n.max() - py) if solid else (60 - 0.35*nh - py))
    # keep the loaf clear of the name by a little more than the usual gap, dropping it (and lengthening the cord) if not
    dist = edt(C < 100); ys, xs = np.where(hm > 100); body = ys > py + 0.5*(hm.shape[0] - py)
    ly = max(ly, 0)
    while True:
        Y = ys[body] + ly; X = xs[body] + lx; ok = (Y >= 0) & (Y < C.shape[0])
        if dist[Y[ok], X[ok]].min() >= 0.45*name.cap: break
        ly += 4
    WD.paste(C, hm, lx, ly)
    d = ImageDraw.Draw(im := Image.fromarray(C)); cw = max(5, round(0.02*width))
    ys_n = np.where((name.m > 100).any(1))[0]; cord_top = 60 + ys_n.max() - 10 if solid else 0
    d.line((lx + px, cord_top, lx + px, ly + py), fill=255, width=cw); C = np.array(im)   # the cord runs on up to the print's top edge
    ys, xs = np.where(C > 60); x0 = xs.min() - 20; C = C[:ys.max()+1, x0:xs.max()+21]
    blk = T.Block(C, nx + name.x0 - x0, nx + name.x1 - x0, name.cap); return [blk]

def stack(top_blocks, di_offset=3):
    body = M.body(); blocks = top_blocks + body; m, g, at = T.compose(blocks)
    di = len(top_blocks) + 2; M.sparkles(m, blocks[di], at[di]); return M.finish(m)

def sheet(cells, path, cols=3, cw=760, ch=900):
    rows = math.ceil(len(cells)/cols); out = Image.new('RGB', (cols*cw + 40, rows*ch + 40), (255, 255, 255)); d = ImageDraw.Draw(out)
    for i, (t, im) in enumerate(cells):
        x = 20 + (i % cols)*cw; y = 20 + (i//cols)*ch; d.text((x, y), t, font=LAB(27), fill=(0, 0, 0))
        f = im.copy(); f.thumbnail((440, 720)); out.paste(f, (x, y + 50), f)
        s = APP/im.width; ph = im.resize((APP, round(im.height*s)), Image.LANCZOS); out.paste(ph, (x + 470, y + 50), ph)
        d.text((x + 470, y + 60 + ph.height), 'phone size', font=LAB(20), fill=(130, 130, 130))
    out.save(path, quality=90)

ARCH = lambda: T.arch('BARRY STYLES', 0.14, 0.86*W, 0.2)

def loaf_sheet():
    cells = [
        ('L0  now: hangs straight, thin cord', stack(top_with_loaf(ARCH()))),
        ('L1  swinging, cord through the name', stack(top_with_loaf(ARCH(), angle=14, cord=1.25, motion=True, through=True))),
        ('L2  straight drop from the top edge', stack(top_with_loaf(ARCH(), cord=1.2, through=True))),
        ('L3  a faceted loaf: the score is the mirror', stack(top_with_loaf(ARCH(), angle=10, cord=1.2, facets=True, motion=True, through=True))),
        ('L4  faceted, swinging, throwing light', stack(top_with_loaf(ARCH(), angle=12, cord=1.2, facets=True, motion=True, rays=True, through=True))),
        ('L5  no loaf: the type alone', Image.open(os.path.join(KIT, 'library/props/tee_27/A.png')) if os.path.exists(os.path.join(KIT, 'library/props/tee_27/A.png')) else stack([ARCH()])),
    ]
    for i, (t, im) in enumerate(cells): im.save(os.path.join(OUT, f'L{i}.png'))
    sheet(cells, os.path.join(KIT, 'review/27 B loaf.jpg'))

def name_sheet(best):
    """BARRY STYLES treated six ways over the same stack, with the chosen loaf"""
    kw = dict(angle=12, cord=1.2, facets=True, motion=True, through=True) if best == 'L3' else dict(angle=14, cord=1.25, motion=True, through=True)
    straight = T.line('BARRY STYLES', T.fit('BARRY STYLES', 0.62*W))
    # N2: straight, tracked, between sparkles
    tr = T.font(1); track = 0.22; px = 0.6*W/(sum(T.font(1000).getlength(c) for c in 'BARRY STYLES')/1000 + track*11)
    L = Image.new('L', (W + 800, round(3*px)), 0); d = ImageDraw.Draw(L); x = 400; f = T.font(px)
    for c in 'BARRY STYLES': d.text((x, 2*px), c, font=f, fill=255, anchor='ls'); x += f.getlength(c) + track*px
    m = np.array(L); ys, xs = np.where(m > 60); m = m[ys.min():ys.max()+1, xs.min():xs.max()+1]
    c = T.cap(px); sp = T.sparkle(0.6*c); gap = round(0.9*c); h = max(m.shape[0], sp.shape[0])
    row = np.zeros((h, m.shape[1] + 2*(sp.shape[1] + gap)), np.uint8)
    WD.paste(row, sp, 0, (h - sp.shape[0])//2); WD.paste(row, m, sp.shape[1] + gap, (h - m.shape[0])//2); WD.paste(row, sp, row.shape[1] - sp.shape[1], (h - sp.shape[0])//2)
    tracked = T.Block(np.pad(row, 20), 20, 20 + row.shape[1], c)
    # N3: BARRY and STYLES either side of the hung loaf, one line, big
    bw = 0.36*W; b1 = T.line('BARRY', T.fit('BARRY', bw)); b2 = T.line('STYLES', T.fit('STYLES', bw*1.1))
    hm, (hx, hy) = hang(0.24*W, angle=0, cord=0.9, facets=kw.get('facets', False))
    Hh = max(hm.shape[0], b1.m.shape[0]) + 200; C = np.zeros((Hh + 400, W + 1200), np.uint8); base = hm.shape[0] - round(0.08*hm.shape[0])
    WD.paste(C, hm, round((W + 1200)/2 - hm.shape[1]/2), 0)
    core = 0.24*W; cx = (W + 1200)/2                      # the loaf's own width, not its glints: the words sit tight to it
    WD.paste(C, b1.m, round(cx - core/2 - 0.06*W - (b1.x1)), base - b1.m.shape[0] + 20)
    WD.paste(C, b2.m, round(cx + core/2 + 0.06*W - b2.x0), base - b2.m.shape[0] + 20)
    ys, xs = np.where(C > 60); C = C[:ys.max()+1, xs.min():xs.max()+1]; either = T.Block(np.pad(C, 20), 20, 20 + C.shape[1], b1.cap)
    # N5: a solid navy bar with the name knocked out of it
    bar_px = T.fit('BARRY STYLES', 0.5*W); f = T.font(bar_px); cb = f.getbbox('BARRY STYLES', anchor='ls'); c5 = T.cap(bar_px)
    padx, pady = round(0.9*c5), round(0.55*c5); bw_, bh_ = cb[2] - cb[0] + 2*padx, c5 + 2*pady
    bar = Image.new('L', (bw_, bh_), 255); ImageDraw.Draw(bar).text((padx - cb[0], pady + c5), 'BARRY STYLES', font=f, fill=0, anchor='ls')
    barb = T.Block(np.pad(np.array(bar), 20), 20, 20 + bw_, c5)
    # N6: the name round the loaf, twice, like the cover's wrap
    lm, (lx, ly) = hang(0.3*W, angle=0, cord=0.35, facets=kw.get('facets', False))
    r = 0.27*W; S = round(2*r + 800); C = np.zeros((S, S), np.uint8); cp = WD.circle_pts(S/2, S/2, r)
    t = 'BARRY STYLES  \u00b7  BARRY STYLES  \u00b7  '; pxr = WD.fill_path_px(t, cp, 0.06); mr, *_ = WD.on_path(t, pxr, cp, 0.06)
    WD.paste(C, mr, round(S/2 - r - 2*pxr), round(S/2 - r - 2*pxr)); WD.paste(C, lm, round(S/2 - lm.shape[1]/2), round(S/2 - lm.shape[0]*0.55))
    ys, xs = np.where(C > 60); C = C[ys.min():ys.max()+1, xs.min():xs.max()+1]; ring = T.Block(np.pad(C, 20), 20, 20 + C.shape[1], T.cap(pxr))
    cells = [
        ('N1  the arc (as now)', stack(top_with_loaf(ARCH(), **kw))),
        ('N2  straight, tracked, between sparkles', stack(top_with_loaf(tracked, **kw))),
        ('N3  BARRY and STYLES either side of it', stack([either])),
        ('N4  a credit line at the foot', None),
        ('N5  knocked out of a navy bar', stack(top_with_loaf(barb, solid=True, **kw))),
        ('N6  wrapped round it, the cover\u2019s trick', stack([ring])),
    ]
    # N4: loaf on top (no name), the name small and tracked under OCCASIONALLY.
    hm, _ = hang(0.34*W, angle=kw['angle'], cord=0.7, facets=kw.get('facets', False), motion=True)
    body = M.body(); foot = tracked
    blocks = [T.Block(np.pad(hm, 20), 20, 20 + hm.shape[1], 0.5*body[1].cap)] + body + [foot]
    m, g, at = T.compose(blocks); M.sparkles(m, blocks[3], at[3]); cells[3] = (cells[3][0], M.finish(m))
    for i, (t, im) in enumerate(cells): im.save(os.path.join(OUT, f'N{i+1}.png'))
    sheet(cells, os.path.join(KIT, 'review/27 B name.jpg'))
    return cells

def tee(width=1400):
    """a plain white crew-neck tee, flat, in Bazza's line: body, short sleeves, a ribbed collar, two soft folds"""
    S = 4; w = width*S; h = round(width*1.12)*S; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    u = w/100; navy = T.NAVY + (255,); lw = round(0.55*u)
    body = [(30*u, 8*u), (40*u, 5*u), (60*u, 5*u), (70*u, 8*u), (94*u, 22*u), (86*u, 37*u), (76*u, 31*u), (76*u, 96*u),
            (24*u, 96*u), (24*u, 31*u), (14*u, 37*u), (6*u, 22*u)]
    d.polygon(body, fill=(255, 255, 255, 255)); d.line(body + [body[0]], fill=navy, width=lw, joint='curve')
    d.chord((40*u, -1*u, 60*u, 15*u), 0, 180, fill=(255, 255, 255, 255)); d.arc((40*u, -1*u, 60*u, 15*u), 0, 180, fill=navy, width=lw)
    d.arc((37.5*u, -4*u, 62.5*u, 17.5*u), 8, 172, fill=navy, width=lw)                         # the rib's outer edge
    d.line((86.5*u, 34*u, 78*u, 29.5*u), fill=navy, width=round(0.35*u)); d.line((13.5*u, 34*u, 22*u, 29.5*u), fill=navy, width=round(0.35*u))  # sleeve hems
    d.line((24*u, 92.5*u, 76*u, 92.5*u), fill=navy, width=round(0.3*u))                       # body hem
    d.line((33*u, 70*u, 36*u, 86*u), fill=navy, width=round(0.25*u)); d.line((66*u, 60*u, 64*u, 74*u), fill=navy, width=round(0.25*u))  # folds
    return im.resize((width, round(width*1.12)), Image.LANCZOS)

def mockups(picks):
    T1 = tee(900); u = 900/100; cols = len(picks)
    out = Image.new('RGB', (cols*980 + 40, 1160), (238, 232, 222)); d = ImageDraw.Draw(out)
    for i, (t, pr) in enumerate(picks):
        x = 40 + i*980; d.text((x, 30), t, font=LAB(30), fill=(0, 0, 0)); sh = T1.copy()
        p = pr.copy(); pw = round(27*u); p = p.resize((pw, round(p.height*pw/p.width)), Image.LANCZOS)   # ~27 cm print on a ~52 cm chest
        sh.alpha_composite(p, (round(50*u - pw/2), round(22*u))); out.paste(sh, (x, 100), sh)   # print top a hand's width below the collar
    out.save(os.path.join(KIT, 'review/27 B tee mockups.jpg'), quality=92)

if __name__ == '__main__':
    import sys
    if 'mock' in sys.argv:
        ims = lambda n: Image.open(os.path.join(OUT, n))
        mockups([('N1  the arc', ims('N1.png')), ('N4  credit at the foot', ims('N4.png')), ('N6  wrapped round it', ims('N6.png')), ('Type alone', ims('L5.png'))])
    if 'loaf' in sys.argv: loaf_sheet()
    if 'name' in sys.argv: name_sheet('L1')
