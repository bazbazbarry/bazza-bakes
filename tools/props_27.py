"""#27 props drawn by Claude in Bazza's line (navy on white, no lettering or logos):
  - his phone lying on the counter, screen on, a music player mid-song: album art square (a little mirror ball), title and artist as
    plain bars (no text), a progress bar part-played, and the back / pause / next controls
  - his AirPods case, lid shut, standing on the counter seen from the front: a soft pebble with the lid seam and a tiny status light
Drawn flat at 4x and laid into the scene by tools/pasteup_27c.py."""
import math
import numpy as np
from PIL import Image, ImageDraw
NAVY = (22, 30, 60, 255); WHITE = (255, 255, 255, 255)
def phone_face(S=4, w=150, h=310):
    W, H = w*S, h*S; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); lw = 3*S
    d.rounded_rectangle((lw, lw, W-lw, H-lw), radius=24*S, fill=WHITE, outline=NAVY, width=lw)             # the body
    b = 9*S; d.rounded_rectangle((b, b, W-b, H-b), radius=18*S, fill=NAVY)                               # the screen, on
    d.rounded_rectangle((W*0.38, b+5*S, W*0.62, b+12*S), radius=4*S, fill=(10, 14, 30, 255))            # the camera island
    # album art: a white square with a little mirror ball in it
    ax0, ay0, aw = W*0.16, H*0.13, W*0.68; d.rounded_rectangle((ax0, ay0, ax0+aw, ay0+aw), radius=6*S, fill=WHITE)
    cx, cy, r = ax0+aw/2, ay0+aw*0.55, aw*0.3
    d.line((cx, ay0+aw*0.08, cx, cy-r), fill=NAVY, width=2*S); d.ellipse((cx-r, cy-r, cx+r, cy+r), outline=NAVY, width=3*S)
    for k in (-0.6, -0.2, 0.2, 0.6):                                                                      # its facets
        yy = cy + k*r; hx = r*math.sqrt(1-k*k); d.line((cx-hx, yy, cx+hx, yy), fill=NAVY, width=int(1.5*S))
        xx = cx + k*r; d.arc((cx - abs(k)*r, cy-r, cx + abs(k)*r, cy+r), 90 if k < 0 else -90, 270 if k < 0 else 90, fill=NAVY, width=int(1.5*S))
    for (sx, sy, q) in ((ax0+aw*0.18, ay0+aw*0.22, 5*S), (ax0+aw*0.84, ay0+aw*0.78, 4*S)):
        d.polygon([(sx, sy-q), (sx+q*0.25, sy-q*0.25), (sx+q, sy), (sx+q*0.25, sy+q*0.25), (sx, sy+q), (sx-q*0.25, sy+q*0.25), (sx-q, sy), (sx-q*0.25, sy-q*0.25)], fill=NAVY)
    # title and artist as bars (no lettering)
    ty = ay0 + aw + H*0.05; d.rounded_rectangle((ax0, ty, ax0+aw*0.72, ty+7*S), radius=3*S, fill=WHITE)
    d.rounded_rectangle((ax0, ty+14*S, ax0+aw*0.45, ty+19*S), radius=3*S, fill=(150, 160, 190, 255))
    # progress, about a third played
    py = ty + 34*S; d.line((ax0, py, ax0+aw, py), fill=(110, 120, 160, 255), width=3*S); d.line((ax0, py, ax0+aw*0.36, py), fill=WHITE, width=3*S)
    d.ellipse((ax0+aw*0.36-5*S, py-5*S, ax0+aw*0.36+5*S, py+5*S), fill=WHITE)
    # controls: back, pause (playing), next
    cy2 = py + 34*S; cx2 = W/2; R = 15*S
    d.ellipse((cx2-R, cy2-R, cx2+R, cy2+R), fill=WHITE)
    d.rectangle((cx2-6*S, cy2-7*S, cx2-2*S, cy2+7*S), fill=NAVY); d.rectangle((cx2+2*S, cy2-7*S, cx2+6*S, cy2+7*S), fill=NAVY)
    for sgn in (-1, 1):
        x = cx2 + sgn*aw*0.32; t = 8*S
        d.polygon([(x - sgn*t*0.2, cy2-t), (x - sgn*t*0.2, cy2+t), (x + sgn*t, cy2)] if sgn > 0 else [(x + t*0.2, cy2-t), (x + t*0.2, cy2+t), (x - t, cy2)], fill=WHITE)
        d.rectangle((x + sgn*t - 1.5*S, cy2-t, x + sgn*t + 1.5*S, cy2+t), fill=WHITE)
    return im
def phone_on_counter(width_px, tilt_deg=-22, squash=0.55):
    """the phone face up on the counter: turned, then squashed to lie flat in the view"""
    f = phone_face(); f = f.rotate(tilt_deg, expand=True, resample=Image.BICUBIC)
    f = f.resize((f.width, round(f.height*squash)), Image.LANCZOS)
    a = np.array(f)[..., 3]; ys, xs = np.where(a > 10); f = f.crop((xs.min(), ys.min(), xs.max()+1, ys.max()+1))
    s = width_px/f.width; return f.resize((round(f.width*s), round(f.height*s)), Image.LANCZOS)
def airpods_case(width_px, S=4):
    """the case standing on the counter, seen from the front, lid shut"""
    w, h = 120*S, 96*S; im = Image.new('RGBA', (w+20*S, h+20*S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); lw = 3*S; o = 10*S
    d.rounded_rectangle((o, o, o+w, o+h), radius=34*S, fill=WHITE, outline=NAVY, width=lw)              # a soft pebble
    seam = o + h*0.36; d.line([(o+2*S, seam), (o+w*0.25, seam+5*S), (o+w*0.75, seam+5*S), (o+w-2*S, seam)], fill=NAVY, width=int(2.6*S), joint='curve')   # the lid seam
    d.ellipse((o+w/2-3.5*S, o+h*0.6-3.5*S, o+w/2+3.5*S, o+h*0.6+3.5*S), fill=NAVY)                       # the status light
    d.arc((o+w*0.16, o+h*0.62, o+w*0.84, o+h*0.98), 20, 160, fill=(200, 205, 220, 255), width=int(1.5*S))     # a soft base line
    s = width_px/im.width; return im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS)
def airpods_case_flat(width_px, tilt_deg=-22, squash=0.55, S=4):
    """the case lying on its back on the counter, lid shut, in the same view as phone_on_counter (turned, squashed), with its depth"""
    w, h = 120*S, 96*S; o = 12*S; lw = 3*S
    top = Image.new('RGBA', (w + 2*o, h + 2*o), (0, 0, 0, 0)); d = ImageDraw.Draw(top)
    d.rounded_rectangle((o, o, o + w, o + h), radius=34*S, fill=WHITE, outline=NAVY, width=lw)
    seam = o + h*0.36; d.line([(o + 2*S, seam), (o + w*0.25, seam + 5*S), (o + w*0.75, seam + 5*S), (o + w - 2*S, seam)], fill=NAVY, width=int(2.6*S), joint='curve')
    d.ellipse((o + w/2 - 3.5*S, o + h*0.62 - 3.5*S, o + w/2 + 3.5*S, o + h*0.62 + 3.5*S), fill=NAVY)
    top = top.rotate(tilt_deg, expand=True, resample=Image.BICUBIC); top = top.resize((top.width, round(top.height*squash)), Image.LANCZOS)
    dep = round(14*S*1.0)                                                          # its thickness (about 21 mm), straight down in the view
    al = np.array(top)[..., 3]; sil = Image.fromarray(np.where(al > 128, 255, 0).astype(np.uint8))
    out = Image.new('RGBA', (top.width, top.height + dep), (0, 0, 0, 0))
    side = Image.new('RGBA', top.size, WHITE); body = Image.new('L', out.size, 0)
    for k in range(0, dep + 1, 2): body.paste(255, (0, k), sil)
    edge = Image.fromarray((np.array(body) > 0).astype(np.uint8)*255)
    from PIL import ImageFilter
    ring = Image.fromarray(((np.array(edge.filter(ImageFilter.MaxFilter(2*lw//S*S + 1))) > 0) & True).astype(np.uint8)*255)
    out.paste(NAVY, (0, 0), ring); out.paste(WHITE, (0, 0), edge.filter(ImageFilter.MinFilter(lw//2*2 + 1)))
    out.alpha_composite(top, (0, 0))
    a = np.array(out)[..., 3]; ys, xs = np.where(a > 10); out = out.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    s = width_px/out.width; return out.resize((round(out.width*s), round(out.height*s)), Image.LANCZOS)
if __name__ == '__main__':
    bg = Image.new('RGBA', (900, 600), (255, 0, 255, 255))
    p = phone_on_counter(340); c = airpods_case(120)
    bg.alpha_composite(p, (120, 200)); bg.alpha_composite(c, (560, 330)); bg.alpha_composite(phone_face().resize((150, 310)), (720, 20))
    bg.convert('RGB').save('/home/claude/posekit/review/27 Phone and case (props).jpg', quality=92)
