"""The verdict gate (31 Dec, after Baz: 'how will you prevent that happening going forward?').
No take gets a verdict, to Baz or in TAKES.md, without passing through this.

Step 1, look:  python3 tools/take_gate.py <pose> <take> <image> --chin <y px of his chin>
   Measures his head (top of hair to chin) as a fraction of the frame and writes build/<pose>/gate_take<n>.png:
   the frame with the 0.30 head guide, and his face blown up beside the approved style sheet. Open it and look.
Step 2, judge: the same command plus every gate, each 'ok' or 'fail:<what>':
   --watch      watch on his LEFT wrist, judged by his body (his chest and face), never by image side
   --face       his face matches the approved style sheet: same fullness, soft features, not gaunt, older or lined
   --moustache  flat chevron, square ends, both level, no droop, as on the character sheet
   --eyes       eyes drawn, pupils on what the pose says he looks at
   --lens       lenses white-filled, no background through a lens past his cheek
   --hands      both hands the same size, five digits each, nothing tucked, doubled, floating or tipless
   --props      approved props only, true size against his head, level and grounded on the counter, no counter line, no Gemini lettering
   --action     what he does reads true: a real person's position, lean and grip; the mood and the rest frame the card asks for; stance unlike the poses beside it
   A recurring failure (the same gate failed on 2 or more takes in FAILS.md) also needs
   --fix "<file>: <what changed>"  naming the system fix (MASTER, rig, builder lint, style sheet), never only a card edit.
Logs the verdict to TAKES.md and each failure to FAILS.md.
"""
import sys, os, argparse, datetime, re
import numpy as np
from PIL import Image, ImageDraw
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GATES=['watch','face','moustache','eyes','lens','hands','props','action']
HEAD=(0.27,0.32)          # approved stills measure 0.29 to 0.31 (RULES 10)
ap=argparse.ArgumentParser(); ap.add_argument('pose'); ap.add_argument('take'); ap.add_argument('img'); ap.add_argument('--chin',type=int,required=True)
for g in GATES: ap.add_argument('--'+g)
ap.add_argument('--fix')
# 2 Jan (#36): a hat reads as his hair top; --top gives the hair line measured by hand (where the hair shows beside the hat)
ap.add_argument('--top',type=int); a=ap.parse_args()
im=Image.open(a.img).convert('RGB'); A=np.asarray(im).astype(int); Hh,W,_=A.shape
r,g,b=A[...,0],A[...,1],A[...,2]; grn=(g>200)&(r<90)&(b<90); mag=(r>200)&(g<90)&(b>200)
ct=int(np.argmax(mag[:,W-40])); obj=~grn&~mag
rows=np.where(obj[:ct-5].sum(1)>3)[0]; top=a.top if a.top else int(rows.min())
frac=(a.chin-top)/Hh
cols=np.where(obj[top:a.chin].sum(0)>3)[0]; hx0,hx1=int(cols.min()),int(cols.max())
# review board
out=os.path.join(KIT,'build',a.pose); os.makedirs(out,exist_ok=True)
fr=im.copy(); d=ImageDraw.Draw(fr)
for y,c in ((top,(255,0,0)),(a.chin,(255,0,0)),(int(top+0.30*Hh),(0,0,255))): d.line([(0,y),(W,y)],fill=c,width=max(2,Hh//300))
fr=fr.resize((1200,round(1200*Hh/W)))
pad=int((a.chin-top)*0.25); face=im.crop((max(0,hx0-pad),max(0,top-pad),min(W,hx1+pad),min(Hh,a.chin+pad)))
face=face.resize((round(face.width*560/face.height),560))
sty=Image.open(os.path.join(KIT,'library/character/Style approved.jpg')).convert('RGB'); sty=sty.resize((round(sty.width*560/sty.height),560))
bw=max(fr.width,face.width+20+sty.width); board=Image.new('RGB',(bw,fr.height+580),(255,255,255))
board.paste(fr,(0,0)); board.paste(face,(0,fr.height+20)); board.paste(sty,(face.width+20,fr.height+20))
bp=os.path.join(out,f'gate_take{a.take}.png'); board.save(bp)
head_ok=HEAD[0]<=frac<=HEAD[1]
# the app stage (RULES 15): at the standard size the phone shows about 4.6 of his head-heights (hair to chin) across
sx=np.where(obj[:ct-6].sum(0)+obj[ct+8:ct+int(0.12*Hh)].sum(0)>8)[0]; scene_w=sx.max()-sx.min()   # skip the counter line and stray jpeg specks (31 Dec: read 5.3 for 3.5)
stage=scene_w/(a.chin-top)
print(f'scene {stage:.1f} head-heights wide ({"ok" if stage<=4.6 else "TOO WIDE for the app stage of 4.6: a prop must be left out or run off the screen edge in the app cut (RULES 15)"})')
print(f'head {frac:.3f} of the frame ({"ok" if head_ok else "FAIL"}, target {HEAD[0]} to {HEAD[1]}); board: {bp}')
answers={k:getattr(a,k) for k in GATES}
if any(v is None for v in answers.values()):
    sys.exit('Step 1 done. Open the board and judge every gate before any verdict: '+', '.join(k for k,v in answers.items() if v is None))
fails={k:v[5:] for k,v in answers.items() if v.startswith('fail')}
if not head_ok: fails['head']=f'{frac:.2f} of the frame'
# recurring failures need a system fix
fp=os.path.join(KIT,'FAILS.md'); past=open(fp).read() if os.path.exists(fp) else '# Gate failures (tools/take_gate.py)\n\n| date | pose | take | gate | what |\n|---|---|---|---|---|\n'
recurring=[k for k in fails if len(re.findall(rf'\| {re.escape(k)} \|',past))>=1]
if recurring and not a.fix:
    sys.exit(f'RECURRING: {", ".join(recurring)} failed before. Fix it in the system (MASTER, rig, builder lint, style sheet) and pass --fix "<file>: <what changed>". A card edit alone is not a fix.')
ts=datetime.datetime.now().strftime('%d %b %H:%M')
with open(fp,'w') as f:
    f.write(past+''.join(f'| {ts} | {a.pose} | {a.take} | {k} | {v} |\n' for k,v in fails.items()))
verdict='PASS' if not fails else 'FAIL: '+'; '.join(f'{k} ({v})' for k,v in fails.items())
with open(os.path.join(KIT,'TAKES.md'),'a') as f:
    f.write(f'- GATE #{a.pose} take {a.take} ({ts}): head {frac:.2f}. {verdict}'+(f'. System fix: {a.fix}' if a.fix else '')+'\n')
print(verdict)
