"""Rough plan for the Flour Times lead picture (Baz, 1 Jan): the bowl on the table, its dough risen far over the rim, the polka-dot
shower cap pinged off into the air top right. The right third stays clear for Claude's callouts (8pm to 8am, +75%). 4:3."""
from PIL import Image, ImageDraw
import math
W, H = 1600, 1200; NV = (22, 34, 71); WH = (255, 255, 255); PIC = (238, 199, 176); TAB = (222, 186, 166)
im = Image.new('RGB', (W, H), PIC); d = ImageDraw.Draw(im)
table = H - 170; d.rectangle((0, table, W, H), fill=TAB); d.line((0, table, W, table), fill=NV, width=8)
R = 330; cx = 600; foot_b = table + 45; cy = foot_b - 0.86*R
d.ellipse((cx - R*0.62, foot_b - 22, cx + R*0.62, foot_b + 22), fill=(205, 170, 152))
d.chord((cx-R, cy-R*0.78, cx+R, cy+R*0.78), 0, 180, fill=WH, outline=NV, width=10)
d.rounded_rectangle((cx-R*0.34, cy+R*0.74, cx+R*0.34, foot_b), radius=14, fill=WH, outline=NV, width=9)
dy = lambda t: cy + R*0.04 - R*0.72*math.sin(t)**1.05
top = [(cx + R*1.1*math.cos(t), dy(t)) for t in [math.pi - i*math.pi/60 for i in range(61)]]
hang = [(cx + R*1.1 - 2*R*1.1*i/40, cy + R*0.08 + R*0.03*math.sin(i*math.pi/5)) for i in range(41)]
d.polygon(top + hang, fill=WH); d.line(top + hang + [top[0]], fill=NV, width=10, joint='curve')
for (ox, oy, rr) in ((-0.6, -0.22, 18), (-0.28, -0.48, 13), (0.1, -0.32, 20), (-0.02, -0.58, 10), (0.4, -0.2, 12)):
    d.ellipse((cx+ox*R-rr, cy+oy*R-rr, cx+ox*R+rr, cy+oy*R+rr), outline=NV, width=5)
# the cap in the air, tipped, with its path from the dome dashed
cap = Image.new('RGBA', (460, 240), (0, 0, 0, 0)); c = ImageDraw.Draw(cap)
c.chord((30, 40, 430, 300), 180, 360, fill=WH, outline=NV, width=9)
for i in range(13):
    x = 34 + i*30.5; c.ellipse((x-17, 152, x+17, 192), fill=WH, outline=NV, width=7)
c.rectangle((30, 158, 430, 172), fill=WH)
for (x, y) in ((110, 118), (175, 82), (245, 70), (315, 88), (372, 126), (160, 140), (235, 124), (300, 140)): c.ellipse((x-15, y-15, x+15, y+15), fill=NV)
cap = cap.resize((391, 204), Image.LANCZOS).rotate(32, expand=True, resample=Image.BICUBIC)
capx, capy = 780, 120; im.paste(cap, (capx, capy), cap); d = ImageDraw.Draw(im)
p0 = (cx + R*0.35, dy(math.pi*0.38) - 10); p1 = (capx + 70, capy + cap.height - 70)
for i in range(0, 30, 2):
    a = (p0[0] + (p1[0]-p0[0])*i/30, p0[1] + (p1[1]-p0[1])*i/30 - 60*math.sin(math.pi*i/30)); b = (p0[0] + (p1[0]-p0[0])*(i+1)/30, p0[1] + (p1[1]-p0[1])*(i+1)/30 - 60*math.sin(math.pi*(i+1)/30))
    d.line((a, b), fill=NV, width=5)
im.save('build/31/pic1/2 Plan.jpg', quality=92); print(im.size)
