"""#31 the Flour Times (v3, 1 Jan 2027). A real FT Weekend broadsheet, folded in half and held open: back page on our left,
front page on our right, on FT salmon. Finished art, laid onto the paper Gemini draws in the scene with his hands kept on top.

Type: Fraunces Bold (masthead, headlines, numbers) and Fira Sans (labels, standfirsts, captions), used as drawn (kerning on, via
raqm). Every stack is set by measured ink, not by font metrics: the gap is measured from the lowest ink of one line (descenders
included) to the highest ink of the next (ascenders included), and all gaps come from one scale. All-caps labels are tracked.
Body text (bars) sits on one baseline grid across both pages. FT teal for up, FT claret for down.
50 px per cm: 75 x 41 cm."""
from PIL import Image, ImageDraw, ImageFont
import math, os, sys

S = 50; W, H = 75*S, 41*S
NV = (22, 34, 71); WH = (255, 255, 255); SAL = (248, 216, 196); PIC = (238, 199, 176)
TEAL = (13, 118, 128); CLA = (153, 15, 61); CREAM = (250, 240, 226)
def mix(a, b, t): return tuple(round(a[i]*(1-t)+b[i]*t) for i in range(3))
TXT = mix(SAL, NV, 0.55); GRID = mix(SAL, NV, 0.28); FOLD = mix(SAL, NV, 0.2)
FR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Fraunces-Bold.ttf')
GF = '/usr/share/fonts/truetype/google-fonts/ofl/firasans/'
_fc = {}
def F(n):
    k = ('F', n)
    if k not in _fc: _fc[k] = ImageFont.truetype(FR, round(n))
    return _fc[k]
def FS(n, w='Regular'):
    k = (w, n)
    if k not in _fc: _fc[k] = ImageFont.truetype(GF+f'FiraSans-{w}.ttf', round(n))
    return _fc[k]

# ---------- the spacing scale (px at 50 px per cm), all gaps measured ink to ink ----------
G1, G2, G3, G4, G5 = 10, 18, 28, 44, 64
TRACK = 0.06                       # all caps labels: +6% of the size

im = Image.new('RGB', (W, H), SAL); d = ImageDraw.Draw(im)
LOG = []
def ink(s, f, x=0, y=0, anchor='ls'): return f.getbbox(s, anchor=anchor)
def top_of(s, f): return -f.getbbox(s, anchor='ls')[1]        # ink above the baseline
def bot_of(s, f): return max(0, f.getbbox(s, anchor='ls')[3]) # ink below the baseline
def capH(f): return -f.getbbox('H', anchor='ls')[1]
def tw(s, f, track=0): return f.getlength(s) + track*f.size*max(0, len(s)-1)
def text(x, base, s, f, fill=NV, align='l', track=0):
    w = tw(s, f, track)
    x0 = x if align == 'l' else (x - w if align == 'r' else x - w/2)
    if not track:
        d.text((x0, base), s, font=f, fill=fill, anchor='ls')
    else:   # tracked: keep the font's own kerning for each pair, add even space
        for i, ch in enumerate(s):
            d.text((x0 + f.getlength(s[:i]) + i*track*f.size, base), ch, font=f, fill=fill, anchor='ls')
    return base
def under(prev_base, prev_s, prev_f, s, f, gap):
    """baseline for s so the ink gap below prev line is exactly gap"""
    b = prev_base + bot_of(prev_s, prev_f) + gap + top_of(s, f)
    LOG.append((prev_s[:24], s[:24], gap)); return b
def below_y(y, s, f, gap): return y + gap + top_of(s, f)       # first line under a hard edge (rule, picture)
def fit(s, mk, maxw, start, track=0):
    n = start
    while tw(s, mk(n), track) > maxw: n -= 1
    return mk(n)
def rule(x0, x1, y, w=3, fill=NV): d.line((x0, y, x1, y), fill=fill, width=w)
def cols(x0, x1, n, g=30):
    w = (x1-x0-g*(n-1))/n; return [(round(x0+i*(w+g)), round(x0+i*(w+g)+w)) for i in range(n)]
BL0, STEP, BAR = 0, 22, 6           # one baseline grid for all body text
def body(x0, y0, x1, y1, ragged=7):
    y = BL0 + STEP*math.ceil((y0 - BL0)/STEP); i = 0
    while y + BAR <= y1:
        e = x1 - ((x1-x0)*0.32 if i % ragged == ragged-1 else 0)
        d.rectangle((x0, y, e, y+BAR), fill=TXT); y += STEP; i += 1
    return y - STEP + BAR
def dashed(p, q, w=3, seg=14, fill=NV):
    L = math.dist(p, q); n = max(2, int(L/seg))
    for i in range(0, n, 2):
        a = (p[0]+(q[0]-p[0])*i/n, p[1]+(q[1]-p[1])*i/n); b = (p[0]+(q[0]-p[0])*min(n, i+1)/n, p[1]+(q[1]-p[1])*min(n, i+1)/n)
        d.line((a, b), fill=fill, width=w)
def arrow(x, base, up, size, f_cap):
    """a solid triangle sitting on the baseline, its height the cap height of the number beside it"""
    h = capH(f_cap); s = h*0.92
    col = TEAL if up else CLA
    if up: d.polygon([(x, base), (x+s, base), (x+s/2, base-h)], fill=col)
    else:  d.polygon([(x, base-h), (x+s, base-h), (x+s/2, base)], fill=col)
    return s

m = 70; P = W//2
d.line((P, 0, P, H), fill=FOLD, width=6)

# ================================ FRONT PAGE (right) ================================
fx0, fx1 = P+m, W-m; C = cols(fx0, fx1, 6)

# ---- skyline: three teasers, icon in a circle, two lines of type centred on the circle ----
def ic_loaf(cx, cy, r):
    base = cy + r*0.42                                   # a tall batard from the side, its score open in a crescent and the ear lifting
    top = [(cx + r*1.06*math.cos(t), base - r*0.9*math.sin(t)**0.75) for t in [math.pi - i*math.pi/60 for i in range(61)]]
    d.polygon(top, fill=WH); d.line(top + [top[0]], fill=NV, width=6, joint='curve')
    lo = [(cx - r*0.72 + r*1.42*t, base - r*0.5 - r*0.34*t - r*0.08*math.sin(t*math.pi)) for t in [i/24 for i in range(25)]]
    hi = [(x + r*0.04*math.sin(i/24*math.pi), y - r*0.2*math.sin(i/24*math.pi)**0.7) for i, (x, y) in enumerate(lo)]
    d.polygon(lo + hi[::-1], fill=NV)                    # the open cut
    ear = [hi[9], (hi[17][0], hi[17][1] - r*0.09), (hi[24][0] + r*0.07, hi[24][1] - r*0.07), hi[24]]
    d.polygon(ear + hi[24:8:-1], fill=WH); d.line(ear, fill=NV, width=5, joint='curve')   # the ear, lifting off the cut
def ic_pot(cx, cy, r):
    for k, ox in enumerate((-0.35, 0, 0.35)):                                          # steam
        pts = [(cx + ox*r + r*0.08*math.sin(t*6.3), cy - r*0.78 - t*r*0.42) for t in [i/16 for i in range(17)]]
        d.line(pts, fill=NV, width=4, joint='curve')
    d.rounded_rectangle((cx-r*0.86, cy-r*0.2, cx+r*0.86, cy+r*0.62), radius=r*0.2, fill=WH, outline=NV, width=6)
    for s in (-1, 1): d.rounded_rectangle((cx+s*r*0.86 - (r*0.22 if s < 0 else 0), cy-r*0.02, cx+s*r*0.86 + (r*0.22 if s > 0 else 0), cy+r*0.16), radius=7, fill=WH, outline=NV, width=5)
    d.chord((cx-r*0.94, cy-r*0.46, cx+r*0.94, cy+r*0.06), 180, 360, fill=WH, outline=NV, width=6); d.line((cx-r*0.94, cy-r*0.2, cx+r*0.94, cy-r*0.2), fill=NV, width=6)
    d.rounded_rectangle((cx-r*0.13, cy-r*0.58, cx+r*0.13, cy-r*0.44), radius=6, fill=WH, outline=NV, width=5)
def ic_basket(cx, cy, r):
    tp, bt = cy - r*0.32, cy + r*0.55                                   # a round proving basket from the side, the dough domed in it
    d.chord((cx - r*0.7, tp - r*0.55, cx + r*0.7, tp + r*0.3), 180, 360, fill=WH, outline=NV, width=6)
    body = [(cx - r*0.95, tp), (cx + r*0.95, tp), (cx + r*0.68, bt), (cx - r*0.68, bt)]
    d.polygon(body, fill=WH); d.line(body + [body[0]], fill=NV, width=6, joint='curve')
    for k in (0.25, 0.5, 0.75):
        y = tp + (bt - tp)*k; hw2 = r*0.95 - (r*0.27)*k; d.line((cx - hw2 + 6, y, cx + hw2 - 6, y), fill=NV, width=4)
TZ = 180
teasers = [(ic_loaf, 'Crust issues', 'Why your ear won\u2019t rise'), (ic_pot, 'Lunch with the FT', 'A Dutch oven, at 250\u00b0C'),
           (ic_basket, 'How to Shape It', 'The weekend\u2019s big fold')]
sky_top = 40; ccy = sky_top + TZ/2
for (a, b), (fn, t1, t2) in zip(cols(fx0, fx1, 3, 40), teasers):
    d.ellipse((a, sky_top, a+TZ, sky_top+TZ), fill=PIC); fn(a+TZ/2, ccy+6, 62)
    f1, f2 = F(40), FS(27)
    # centre the two-line block's ink on the circle's centre
    dsc, asc2 = bot_of('gjpqy', f1), top_of('bdfhkl', f2)
    blk = capH(f1) + dsc + G2 + asc2                     # cap top of line 1 to baseline of line 2
    b1 = ccy - blk/2 + capH(f1); b2 = b1 + dsc + G2 + asc2
    text(a+TZ+26, b1, t1, f1); text(a+TZ+26, b2, t2, f2)
r1 = sky_top + TZ + G4; rule(fx0, fx1, r1, 3)

# ---- masthead, rules, dateline ----
fm = fit('FLOUR TIMES', F, fx1-fx0, 230)
mb = below_y(r1, 'FLOUR TIMES', fm, G4); text((fx0+fx1)/2, mb, 'FLOUR TIMES', fm, align='c')
r2 = mb + G4; rule(fx0, fx1, r2, 8); rule(fx0, fx1, r2+14, 2)
fd = FS(24, 'SemiBold')
db = below_y(r2+14, 'SATURDAY', fd, G2)
text(fx0, db, 'SATURDAY 2 JANUARY 2027', fd, track=TRACK)
text((fx0+fx1)/2, db, 'FT WEEKEND  \u00b7  RISING EDITION', fd, align='c', track=TRACK)
text(fx1, db, '\u00a31 OR ONE SCOOP OF FLOUR', fd, align='r', track=TRACK)
r3 = db + G2; rule(fx0, fx1, r3, 2)
T = r3 + G4                                           # the top of the news on the front page

# ---- World Starters: the FT's World Markets box ----
a, b = C[0]; fl = FS(22, 'Bold')
hb_h = 50; d.rectangle((a, T, b, T+hb_h), fill=NV)
text((a+b)/2, T + hb_h/2 + capH(fl)/2, 'WORLD STARTERS', fl, fill=WH, align='c', track=TRACK)
rows = [('Bubbles', True, '75%'), ('Rye', True, '12%'), ('Spelt', False, '3%'), ('White', True, '8%'), ('Wholemeal', True, '5%'), ('Discard', False, '40%')]
fr, fn_ = FS(24), F(26); rh = 50; y = T + hb_h
for nm, up, pc in rows:
    base = y + rh/2 + capH(fr)/2
    text(a+6, base, nm, fr); text(b-6, base, pc, fn_, align='r')
    arrow(b - 6 - tw(pc, fn_) - 14 - capH(fn_)*0.92, base, up, 0, fn_)
    y += rh; rule(a, b, y, 1, GRID)
rule(a, b, y, 3)
body(a, y + G4, b, 1800)

# ---- the lead: headline on one line across five columns, standfirst ----
a, b = C[1][0], C[5][1]
hl = 'Dough up 75% overnight'; fh = fit(hl, F, b-a, 140)
hb = T + top_of(hl, fh); text(a, hb, hl, fh)
sf = 'Bakers race to shape as the night\u2019s rise beats every forecast'; fsf = FS(38)
sb = under(hb, hl, fh, sf, fsf, G3); text(a, sb, sf, fsf)

# ---- the lead picture: the bowl, its dough risen right over the rim, the polka-dot shower cap pushed off the top ----
px0, px1 = C[1][0], C[3][1]; py0 = sb + bot_of(sf, fsf) + G4; py1 = py0 + 640
d.rectangle((px0, py0, px1, py1), fill=PIC)
table = py1 - 92; d.rectangle((px0, table, px1, py1), fill=mix(PIC, NV, 0.1)); rule(px0, px1, table, 5)
R = 236; cx = (px0 + px1)/2 - 60
foot_b = table + 26                                      # the foot stands on the table, a little in front of its back edge
cy = foot_b - 0.86*R
d.ellipse((cx - R*0.62, foot_b - 14, cx + R*0.62, foot_b + 14), fill=mix(PIC, NV, 0.3))          # its shadow, right under the foot
d.chord((cx-R, cy-R*0.78, cx+R, cy+R*0.78), 0, 180, fill=WH, outline=NV, width=8)                 # the bowl
d.rounded_rectangle((cx-R*0.34, cy+R*0.74, cx+R*0.34, foot_b), radius=10, fill=WH, outline=NV, width=7)
def hw(y): return R*math.sqrt(max(0, 1 - ((y-cy)/(0.78*R))**2))
for yy in (cy + R*0.14, cy + R*0.22): d.line((cx - hw(yy) + 6, yy, cx + hw(yy) - 6, yy), fill=NV, width=5)      # the bowl's two stripes
lvl = cy + R*0.5                                                                                   # where the dough was at 8pm
dashed((cx - hw(lvl) + 10, lvl), (cx + hw(lvl) - 10, lvl), w=4, seg=16, fill=TEAL)
def dome_y(t): return cy + R*0.04 - R*0.64*math.sin(t)**1.05
topc = [(cx + R*1.08*math.cos(t), dome_y(t)) for t in [math.pi - i*math.pi/60 for i in range(61)]]
hang = [(cx + R*1.08 - 2*R*1.08*i/40, cy + R*0.07 + R*0.025*math.sin(i*math.pi/5)) for i in range(41)]      # its edge, hanging just over the rim
d.polygon(topc + hang, fill=WH); d.line(topc + hang + [topc[0]], fill=NV, width=8, joint='curve')
for (ox, oy, rr) in ((-0.62, -0.2, 13), (-0.3, -0.44, 10), (0.08, -0.3, 15), (-0.02, -0.52, 8), (-0.5, -0.38, 7), (0.3, -0.15, 9)):
    d.ellipse((cx+ox*R-rr, cy+oy*R-rr, cx+ox*R+rr, cy+oy*R+rr), outline=NV, width=4)
# the shower cap, scrunched small and slipping off the right of the dome
cap = Image.new('RGBA', (460, 240), (0, 0, 0, 0)); c = ImageDraw.Draw(cap)
c.chord((30, 40, 430, 300), 180, 360, fill=WH, outline=NV, width=11)
for i in range(13):
    x = 34 + i*30.5; c.ellipse((x-17, 152, x+17, 192), fill=WH, outline=NV, width=9)
c.rectangle((30, 158, 430, 172), fill=WH); c.line((30, 166, 430, 166), fill=NV, width=9)
for (x, y) in ((110, 118), (175, 82), (245, 70), (315, 88), (372, 126), (160, 140), (235, 124), (300, 140)):
    c.ellipse((x-14, y-14, x+14, y+14), fill=NV)
cw = round(R*1.05); cap = cap.resize((cw, round(cap.height*cw/cap.width)), Image.LANCZOS).rotate(-24, expand=True, resample=Image.BICUBIC)
tc = math.pi*0.3; ccx = cx + R*1.08*math.cos(tc); ccy2 = dome_y(tc)
im.paste(cap, (round(ccx - cap.width*0.5), round(ccy2 - cap.height*0.7)), cap); d = ImageDraw.Draw(im)
dtop = dome_y(math.pi/2)
# its measurement: 8pm to 8am, +75%
mx = cx + R*1.42
d.line((mx, lvl, mx, dtop + 6), fill=TEAL, width=5)
for y in (lvl, dtop + 6): d.line((mx-14, y, mx+14, y), fill=TEAL, width=5)
dashed((cx + R*0.1, dtop + 6), (mx - 16, dtop + 6), w=3, seg=12, fill=TEAL)
fa = F(44); fsm = FS(22, 'SemiBold')
text(mx + 22, (lvl + dtop)/2 + capH(fa)/2, '+75%', fa, fill=TEAL)
text(mx + 22, lvl + capH(fsm)/2, '8PM', fsm, fill=TEAL, track=TRACK); text(mx + 22, dtop + 6 + capH(fsm)/2, '8AM', fsm, fill=TEAL, track=TRACK)
# ---- the finished lead picture (Gemini take 3, keyed by tools/lead_pic_31.py) with its callouts ----
LEAD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'library/props/Flour Times lead picture.png')
if os.path.exists(LEAD):
    lp = Image.open(LEAD).convert('RGB'); k = (px1 - px0)/lp.width
    d.rectangle((px0, py0, px1 + 1, py1 + 1), fill=SAL)
    lp = lp.resize((px1 - px0 + 1, round(lp.height*k)), Image.LANCZOS); py1 = py0 + lp.height - 1; im.paste(lp, (px0, py0)); d = ImageDraw.Draw(im)
    P2 = lambda x, y: (px0 + (x - 120)*k, py0 + (y - 330)*k)
    # where the dough was at 8pm, dashed across the bowl
    dashed(P2(318, 1440), P2(994, 1440), w=4, seg=16, fill=TEAL)
    fcl, fbig = FS(23, 'SemiBold'), F(46)
    lx = px0 + (px1 - px0)*0.655                                   # one left edge for all three callouts
    def callout(tgt, lines):
        """a level leader from the target to the label; the label's first line centred on it, later lines stacked by ink"""
        f0 = lines[0][1]; base = tgt[1] + capH(f0)/2; b = base
        for i, (t, f) in enumerate(lines):
            if i: b = under(b, lines[i-1][0], lines[i-1][1], t, f, G1)
            text(lx, b, t, f, fill=TEAL)
        d.line((tgt, (lx - 16, tgt[1])), fill=TEAL, width=3); d.ellipse((tgt[0]-7, tgt[1]-7, tgt[0]+7, tgt[1]+7), fill=TEAL)
    callout(P2(1238, 930), [('6.12am: cap off', fcl)])
    callout(P2(1078, 1262), [('Still hanging on', fcl)])
    callout(P2(994, 1440), [('8pm: it was here', fcl)])
cp = 'Last night\u2019s dough, this morning. Nobody has touched it, officially'; fcp = FS(24, 'Italic')
cpb = below_y(py1, cp, fcp, G2); text(px0, cpb, cp, fcp)

# ---- the chart: FT style, with the night annotated ----
a, b = C[4][0], C[5][1]
ct, cs = 'Rising fast', 'Dough volume, % rise since mixing'; fct, fcs = F(46), FS(26)
ctb = py0 + top_of(ct, fct); text(a, ctb, ct, fct); csb = under(ctb, ct, fct, cs, fcs, G1); text(a, csb, cs, fcs)
fax = FS(24)
gx0, gx1 = a, b - 58; gy0 = csb + bot_of(cs, fcs) + G4 + 40; gy1 = py1 - 36
for v in (0, 25, 50, 75):
    y = gy1 - (gy1-gy0)*v/80; rule(gx0, gx1, y, 4 if v == 0 else 2, NV if v == 0 else GRID)
    text(b, y + capH(fax)/2, str(v), fax, align='r')
for i, l in enumerate(('8pm', '11pm', '2am', '5am', '8am')): text(gx0 + (gx1-gx0)*i/4, below_y(gy1, l, fax, G2), l, fax, align='l' if i == 0 else ('r' if i == 4 else 'c'))
def curve(t): return 75*(1/(1+math.exp(-9*(t-0.55))) - 0.007)/0.98
pts = [(gx0 + (gx1-gx0)*t, gy1 - (gy1-gy0)*curve(t)/80) for t in [i/60 for i in range(61)]]
xb = gx0 + (gx1-gx0)*0.25; dashed((xb, gy1 - 4), (xb, gy0 - 6), w=3, seg=12, fill=NV)
fan = FS(24, 'Italic'); y75 = gy1 - (gy1-gy0)*75/80; text(xb + 12, y75 + G2 + capH(fan), 'Bedtime', fan)
d.line(pts, fill=CLA, width=9, joint='curve'); ex, ey = pts[-1]; d.ellipse((ex-14, ey-14, ex+14, ey+14), fill=CLA)
text(ex - 26, ey - G2 - 4, '+75%', F(40), fill=CLA, align='r')
src = 'Source: the rubber band on the jar'; text(a, cpb, src, fcp)        # shares the caption line

for (x0, x1) in C[1:6]: body(x0, cpb + bot_of(cp, fcp) + G4, x1, H - 300)

# ---- basement: a light story across the foot ----
rb = H - 272; rule(C[1][0], fx1, rb, 3)
bs = 'Man, 35, insists he will not eat it all in one go'; fbs = fit(bs, F, fx1 - C[1][0], 60)
bb = below_y(rb, bs, fbs, G3); text(C[1][0], bb, bs, fbs)
for (x0, x1) in cols(C[1][0], fx1, 4): body(x0, bb + bot_of(bs, fbs) + G3, x1, H - m)
body(C[0][0], 1800 + STEP*2, C[0][1], H - m)

# ================================ BACK PAGE (left) ================================
bx0, bx1 = m, P - m; B = cols(bx0, bx1, 6)
ff = FS(26, 'SemiBold'); fb = ffb = 84
text(bx0, fb, '24', F(34)); text((bx0+bx1)/2, fb, 'FLOUR TIMES WEEKEND', ff, align='c', track=TRACK); text(bx1, fb, '2 January 2027', FS(26), align='r')
rt = fb + G3; rule(bx0, bx1, rt, 3)
BT = rt + G4                                           # the top of the news on the back page

# ---- Knead to Know: the Lex column ----
a, b = B[0][0], B[1][1]; d.rectangle((a, BT, b, H-m), outline=NV, width=4)
hh = 118; d.rectangle((a, BT, b, BT+hh), fill=NV)
fk = fit('KNEAD TO KNOW', F, b - a - 2*26, 76, TRACK*0.5)
text(a + 26, BT + hh/2 + capH(fk)/2, 'KNEAD TO KNOW', fk, fill=WH, track=TRACK*0.5)
y = BT + hh; fli = FS(30, 'Bold')
for lead, n in (('Crumb structure', 9), ('Proofing baskets', 8), ('Discard', 7)):
    lb = below_y(y, lead, fli, G4 if y == BT + hh else G4); text(a + 24, lb, lead, fli)
    y = body(a + 24, lb + G2, b - 24, lb + G2 + STEP*n)
fcl = FS(24, 'SemiBold'); cl = 'Proof times, hours'
clb = below_y(y, cl, fcl, G4); text(a + 24, clb, cl, fcl)
bars = [(0.35, 'Fri'), (0.55, 'Sat'), (0.9, 'Sun'), (0.5, 'Mon')]; bw = (b - a - 48 - 3*26)/4; base = clb + G3 + 190
for i, (v, l) in enumerate(bars):
    x = a + 24 + i*(bw + 26); d.rectangle((x, base - 180*v, x + bw, base), fill=CLA if l == 'Sun' else NV)
    text(x + bw/2, below_y(base, l, fax, G2), l, fax, align='c')
rule(a + 24, b - 24, base, 3)
body(a + 24, base + 80, b - 24, H - m - 24)

# ---- the story: Starter shares bubble ----
a, b = B[2][0], B[3][1]
h1, h2 = 'Starter', 'shares bubble'; fsh = fit(h2, F, b - a, 96)
s1 = BT + top_of(h1, fsh); text(a, s1, h1, fsh)
s2 = under(s1, h1, fsh, h2, fsh, round(capH(fsh)*0.34)); text(a, s2, h2, fsh)
st = 'Investors pile in as the jar doubles by lunch'; fst = fit(st, FS, b - a, 32)
s3 = under(s2, h2, fsh, st, fst, G3); text(a, s3, st, fst)
px0, px1 = a, b; py0 = s3 + bot_of(st, fst) + G4; py1 = py0 + 560; d.rectangle((px0, py0, px1, py1), fill=PIC)
jt = py1 - 78; d.rectangle((px0, jt, px1, py1), fill=mix(PIC, NV, 0.1)); rule(px0, px1, jt, 5)
jx = (px0 + px1)/2; jw, jh = 132, 300; jb = jt + 20
d.ellipse((jx - jw*0.9, jb - 12, jx + jw*0.9, jb + 12), fill=mix(PIC, NV, 0.3))
d.rounded_rectangle((jx-jw, jb-jh, jx+jw, jb), radius=62, fill=WH, outline=NV, width=8)
lv = jb - jh*0.86; d.rounded_rectangle((jx-jw+10, lv, jx+jw-10, jb-10), radius=54, fill=CREAM); d.line((jx-jw+16, lv, jx+jw-16, lv), fill=NV, width=5)
band = jb - jh*0.42; d.line((jx-jw-8, band, jx+jw+8, band), fill=CLA, width=13)                   # the rubber band, where it started
for (ox, oy, rr) in ((-0.5, 0.2, 16), (0.3, 0.12, 12), (-0.1, 0.36, 10), (0.55, 0.5, 14), (0.1, 0.62, 9), (-0.6, 0.7, 9), (0.2, 0.78, 7)):
    d.ellipse((jx+ox*jw-rr, jb-jh*oy-rr, jx+ox*jw+rr, jb-jh*oy+rr), outline=NV, width=4)
jtop = jb - jh
d.rounded_rectangle((jx-jw*0.86, jtop-24, jx+jw*0.86, jtop+6), radius=8, fill=WH, outline=NV, width=7)
d.chord((jx-jw*0.86, jtop-86, jx+jw*0.86, jtop+34), 180, 360, fill=WH, outline=NV, width=7)
d.line((jx+jw*0.86, jtop-10, jx+jw*1.08, jtop+44), fill=NV, width=6); d.line((jx+jw*1.08, jtop+44, jx+jw*0.7, jtop+44), fill=NV, width=6)
for (ox, dy, rr) in ((-0.38, 60, 12), (0.02, 104, 16), (0.4, 76, 9)):
    d.ellipse((jx+ox*jw-rr, jtop-86-dy-rr, jx+ox*jw+rr, jtop-86-dy+rr), outline=NV, width=4)
JAR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'library/props/Flour Times jar picture.png')
if os.path.exists(JAR):
    d.rectangle((px0, s3 + bot_of(st, fst) + 4, px1 + 1, py1 + 1), fill=SAL)   # clears the old drawn jar, its escaping bubbles too
    jp = Image.open(JAR).convert('RGB'); k = (px1 - px0 + 1)/jp.width
    jp = jp.resize((px1 - px0 + 1, round(jp.height*k)), Image.LANCZOS); py1 = py0 + jp.height - 1; im.paste(jp, (px0, py0)); d = ImageDraw.Draw(im)
    P3 = lambda x, y: (px0 + x*k, py0 + y*k); fcl = FS(23, 'SemiBold'); lx = px0 + (px1 - px0)*0.6
    def callout3(tgt, t, right_to=None):
        base = tgt[1] + capH(fcl)/2
        if right_to is None:
            text(lx, base, t, fcl, fill=TEAL); d.line((tgt, (lx - 16, tgt[1])), fill=TEAL, width=3)
        else:
            text(right_to, base, t, fcl, fill=TEAL, align='r'); d.line(((right_to + 16, tgt[1]), tgt), fill=TEAL, width=3)
        d.ellipse((tgt[0]-7, tgt[1]-7, tgt[0]+7, tgt[1]+7), fill=TEAL)
    callout3(P3(1560, 322), '12.31pm: pop', right_to=P3(1330, 0)[0])
    callout3(P3(935, 1150), '11am: doubled')
    callout3(P3(1034, 1590), '7am: fed to here')
c2 = 'Bubbles, pictured at the top of the market'; c2b = below_y(py1, c2, fcp, G2); text(a, c2b, c2, fcp)
for (x0, x1) in cols(a, b, 2): body(x0, c2b + bot_of(c2, fcp) + G4, x1, H - m)

# ---- Starters & valuations: an index chart and a markets table of very different jars ----
a, b = B[4][0], B[5][1]; d.rectangle((a, BT, b, H-m), outline=NV, width=4)
sv = 'Starters & valuations'; fsv = fit(sv, F, b - a - 40, 46)
svb = BT + G3 + top_of(sv, fsv); text(a + 20, svb, sv, fsv); rv = svb + G3; rule(a, b, rv, 3)
# the index
fi, fiv = FS(24, 'SemiBold'), F(40)
ib = below_y(rv, 'BUBBLE 100', fiv, G3)
text(a + 20, ib, 'BUBBLE 100', fi, track=TRACK); text(b - 20, ib, '4,821', fiv, align='r')
chg = '2.4%'; fcg = F(28); cgb = under(ib, '4,821', fiv, chg, fcg, G1)
text(b - 20, cgb, chg, fcg, fill=TEAL, align='r'); arrow(b - 20 - tw(chg, fcg) - 10 - capH(fcg)*0.92, cgb, True, 0, fcg)
ix0, ix1 = a + 20, b - 20; iy0, iy1 = cgb + G3, cgb + G3 + 190
vals = [40, 44, 41, 47, 52, 49, 55, 58, 54, 61, 66, 63, 70, 74, 72, 79, 85, 83, 90, 96]
pts = [(ix0 + (ix1-ix0)*i/(len(vals)-1), iy1 - (iy1-iy0)*(v-35)/65) for i, v in enumerate(vals)]
for k in (0.33, 0.66): rule(ix0, ix1, iy0 + (iy1-iy0)*k, 1, GRID)
d.line(pts, fill=TEAL, width=6, joint='curve'); rule(ix0, ix1, iy1, 3)
ft2 = FS(20)
for i, l in enumerate(('Mon', 'Tue', 'Wed', 'Thu', 'Fri')): text(ix0 + (ix1-ix0)*i/4, below_y(iy1, l, ft2, G1), l, ft2, align='l' if i == 0 else ('r' if i == 4 else 'c'))
th = iy1 + G1 + top_of('Mon', ft2) + G4
rule(a, b, th, 3)
# table header
fth = FS(19, 'SemiBold'); thb = below_y(th, 'STARTER', fth, G2)
text(a + 20, thb, 'STARTER', fth, track=TRACK); text(b - 20, thb, '24H  \u00b7  WEEK', fth, align='r', track=TRACK); 
t0 = thb + G2; rule(a, b, t0, 1, NV)
def jar(x, yb, w, h, kind, lv, rr=14):
    d.rounded_rectangle((x-w/2, yb-h, x+w/2, yb), radius=rr, fill=WH, outline=NV, width=4)
    top = yb - 4 - (h-8)*lv; d.rounded_rectangle((x-w/2+5, top, x+w/2-5, yb-5), radius=max(4, rr-5), fill=CREAM); d.line((x-w/2+6, top, x+w/2-6, top), fill=NV, width=3)
    for (ox, oy) in ((-0.22, 0.25), (0.2, 0.5), (-0.05, 0.7)):
        yy = yb - h*oy
        if yy > top + 6: d.ellipse((x+ox*w-4, yy-4, x+ox*w+4, yy+4), outline=NV, width=2)
    t = yb - h
    if kind == 'clip':
        d.rectangle((x-w*0.42, t-8, x+w*0.42, t+2), fill=WH, outline=NV, width=3); d.chord((x-w*0.42, t-28, x+w*0.42, t+10), 180, 360, fill=WH, outline=NV, width=3)
        d.line((x+w*0.42, t-4, x+w*0.56, t+16), fill=NV, width=3)
    elif kind == 'screw':
        d.rectangle((x-w*0.46, t-18, x+w*0.46, t+2), fill=WH, outline=NV, width=3)
        for k in range(1, 6): xx = x - w*0.46 + k*w*0.92/6; d.line((xx, t-15, xx, t-1), fill=NV, width=2)
    elif kind == 'weck':
        d.rectangle((x-w*0.5, t-8, x+w*0.5, t+2), fill=WH, outline=NV, width=3)
        for s in (-1, 1): d.line((x+s*w*0.5, t-8, x+s*w*0.5, t+14), fill=NV, width=4)
    elif kind == 'cloth':
        cl = [(x-w*0.62, t+14), (x-w*0.5, t-14), (x+w*0.5, t-14), (x+w*0.62, t+14), (x+w*0.36, t+6), (x+w*0.1, t+16), (x-w*0.16, t+6), (x-w*0.4, t+16)]
        d.polygon(cl, fill=WH, outline=NV); d.line(cl + [cl[0]], fill=NV, width=3); d.line((x-w*0.5, t+2, x+w*0.5, t+2), fill=CLA, width=4)
    elif kind == 'cork':
        d.rounded_rectangle((x-w*0.26, t-20, x+w*0.26, t+2), radius=5, fill=mix(WH, PIC, 0.6), outline=NV, width=3)
def spark(x0, x1, yt, yb_, vs, up):
    lo, hi = min(vs), max(vs); pp = [(x0 + (x1-x0)*i/(len(vs)-1), yb_ - (yb_-yt)*(v-lo)/max(1e-6, hi-lo)) for i, v in enumerate(vs)]
    d.line(pp, fill=NV, width=3, joint='curve'); ex, ey = pp[-1]; d.ellipse((ex-6, ey-6, ex+6, ey+6), fill=TEAL if up else CLA)
table = [('Bubbles', 'The original, in the fridge', 'clip', 46, 74, 0.82, '+12%', [3, 4, 4, 5, 7, 8, 9]),
         ('Clint Yeastwood', 'Rye, fed at 7am', 'screw', 48, 66, 0.64, '+8%', [4, 5, 4, 6, 6, 7, 8]),
         ('Bread Pitt', 'Spelt, a slow riser', 'weck', 52, 58, 0.55, '+5%', [5, 5, 6, 5, 6, 6, 7]),
         ('Doughy Parton', 'Wholemeal, 9 to 5', 'cloth', 46, 70, 0.34, '\u22123%', [7, 7, 6, 6, 5, 5, 4]),
         ('Yeast Side Story', 'White, 100% hydration', 'cork', 36, 80, 0.7, '+9%', [3, 4, 5, 5, 6, 7, 8]),
         ('Sour Power', 'Rye, very lively', 'clip', 40, 84, 0.94, '+15%', [2, 3, 5, 6, 7, 9, 11]),
         ('Mother Hubbard', 'Cupboard bare since June', 'screw', 56, 48, 0.2, '\u22126%', [8, 7, 7, 6, 5, 4, 3]),
         ('Rye Society', 'Members only', 'weck', 44, 72, 0.46, '+2%', [5, 5, 6, 5, 5, 6, 6])]
rH = (H - m - 4 - t0)/len(table); fnm, fsub, fpc = F(30), FS(21), F(30)
for i, (nm, sub, kind, jw2, jh2, lv2, pc, sp) in enumerate(table):
    y = t0 + i*rH; up = not pc.startswith('\u2212')
    jar(a + 64, y + rH - 18, jw2*1.45, min(rH - 52, jh2*1.45), kind, lv2, rr=18)
    blk = top_of(nm, fnm) + bot_of(nm, fnm) + G1 + top_of(sub, fsub) + bot_of(sub, fsub)
    nb = y + rH/2 - blk/2 + top_of(nm, fnm); sb2 = under(nb, nm, fnm, sub, fsub, G1)
    text(a + 130, nb, nm, fnm); text(a + 130, sb2, sub, fsub, fill=mix(NV, SAL, 0.25))
    num = pc[1:]; text(b - 20, nb, num, fpc, fill=TEAL if up else CLA, align='r')
    arrow(b - 20 - tw(num, fpc) - 10 - capH(fpc)*0.92, nb, up, 0, fpc)
    spark(b - 136, b - 26, nb + G3, nb + G3 + 30, sp, up)
    if i < len(table) - 1: rule(a + 16, b - 16, y + rH, 1, GRID)

out = sys.argv[1] if len(sys.argv) > 1 else 'review/Flour Times.png'
im.save(out); print(im.size)
for l in LOG: print('gap', l)
