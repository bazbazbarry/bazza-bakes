"""#27 Barry Styles: the tee print, set flat at print size, then checked at the size it shows in the app.

The real album tee carries only the title, so ours does too: the title with a bread pun, keeping its full stop and comma.
Type: the app's own Fraunces at its designed Soft Black setting (opsz 144, wght 900, SOFT 100), which is the 70s disco
face already in the brand. Nothing redrawn, stretched or condensed: sizes only, and gaps set by measured ink.

Usage: python3 tools/tee_27.py  -> library/props/Barry Styles tee (print).png and review/27 Tee print.png
"""
import os
from PIL import Image, ImageDraw, ImageFont
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAVY = (22, 34, 71)
BLACK = os.path.join(KIT, 'tools/Fraunces-SoftBlack.ttf')

def ink(text, px):
    """the line's ink box at a size: (x0, y0, x1, y1) relative to the pen, from the real glyph outlines"""
    f = ImageFont.truetype(BLACK, px); return f, f.getbbox(text, anchor='ls')

HANG = '.,'
def fit(text, width, ref=1000):
    """the size whose letters' ink is exactly this wide; a closing full stop or comma hangs past the measure, as good
    setting does, so the letters line up and a comma's tail drops beside the line below instead of onto it"""
    core = text.rstrip(HANG) or text; _, b = ink(core, ref); return round(ref * width / (b[2] - b[0]))

def stack(lines, width, k=0.33, clear=0.14):
    """lines set to one letter width and stacked by eye, not by number:
    - the white between two lines grows with the type either side of it (k x their mean cap height), since the same
      gap under big type looks tighter than under small type
    - where a hanging comma's tail drops towards the next line, that gap opens until the tail clears the next line's
      ink by at least `clear` x that line's cap height"""
    import numpy as np
    rows = []
    for t in lines:
        px = fit(t, width); f, _ = ink(t, px); cap = -f.getbbox('H', anchor='ls')[1]
        core = t.rstrip(HANG) or t; cb = f.getbbox(core, anchor='ls')
        L = Image.new('L', (width + 400, round(cap * 1.8)), 0); base = round(cap * 1.25)
        ImageDraw.Draw(L).text((-cb[0], base), t, font=f, fill=255, anchor='ls')
        rows.append(dict(t=t, cap=cap, base=base, m=np.array(L) > 100, img=L))
    ys = [rows[0]['cap']]; self_gaps = []
    for a, b in zip(rows, rows[1:]):
        g = round(k * (a['cap'] + b['cap']) / 2)
        while True:                                            # measured ink clearance between the two rows
            dy = g + b['cap']                                  # baseline to baseline
            ya, xa = np.where(a['m']); yb, xb = np.where(b['m'])
            A = np.zeros((a['m'].shape[0] + dy + b['m'].shape[0], width + 400), bool)
            A[ya - a['base'] + a['base'], xa] = True
            B = np.zeros_like(A); B[yb - b['base'] + a['base'] + dy, xb] = True
            from scipy.ndimage import distance_transform_edt as edt
            dist = edt(~A)[B].min()
            if dist >= clear * b['cap']: break
            g += 2
        self_gaps.append(g); ys.append(ys[-1] + g + b['cap'])
    im = Image.new('RGBA', (width + 400, ys[-1] + 400), (0, 0, 0, 0))
    for r, y in zip(rows, ys):
        lay = Image.new('RGBA', r['img'].size, NAVY + (0,)); lay.putalpha(r['img'])
        im.alpha_composite(lay, (0, y - r['base']))
    print('  gaps (px of ink white):', self_gaps, 'caps', [r['cap'] for r in rows])
    a = im.getbbox(); return im.crop((0, a[1], a[2], a[3]))

def two_tier(big, small, width, gap, gap2):
    """the pun big, the rest smaller and one ink width: B"""
    top = stack(big, width); bot = stack(small, width)
    im = Image.new('RGBA', (width, top.height + gap2 + bot.height), (0, 0, 0, 0))
    im.alpha_composite(top, ((width - top.width)//2, 0)); im.alpha_composite(bot, ((width - bot.width)//2, top.height + gap2))
    return im

W = 1600
A = stack(['KNEAD ALL', 'THE TIME.', 'DISCO,', 'OCCASIONALLY.'], W)
B = two_tier(['KNEAD ALL', 'THE TIME.'], ['DISCO, OCCASIONALLY.'], W, 80, 110)

# at the size it shows: the print spans ~0.9 of his head unit across the chest; his head (hair to moustache) is 69 px on a
# 375 screen and ~0.82 of the head unit, so 0.9 units is 0.9/0.82*69 = 76 CSS px, drawn at 3x on a phone = 227 device px
APP = round(0.9 / 0.82 * 69 * 3)
out = Image.new('RGB', (2 * 760 + 120, 1500), (255, 255, 255)); d = ImageDraw.Draw(out)
lab = ImageFont.truetype(os.path.join(KIT, 'tools/Fraunces-Bold.ttf'), 34)
for i, (k, im) in enumerate((('A  one width, four lines', A), ('B  the pun big, the rest one line', B))):
    x = 40 + i * 800
    flat = im.copy(); flat.thumbnail((720, 720)); out.paste(flat, (x, 90), flat); d.text((x, 30), k, font=lab, fill=(0, 0, 0))
    s = APP / im.width; ph = im.resize((APP, round(im.height * s)), Image.LANCZOS)
    d.text((x, 860), 'on the phone, actual device pixels', font=lab, fill=(0, 0, 0)); out.paste(ph, (x, 920), ph)
    big = ph.resize((ph.width * 2, ph.height * 2), Image.NEAREST); d.text((x + 260, 860), 'x2', font=lab, fill=(0, 0, 0))
    out.paste(big, (x + 260, 920), big)
os.makedirs(os.path.join(KIT, 'review'), exist_ok=True)
out.save(os.path.join(KIT, 'review/27 Tee print options.jpg'), quality=92)
A.save('/tmp/teeA.png'); B.save('/tmp/teeB.png'); print('app print width', APP, 'device px; A', A.size, 'B', B.size)
