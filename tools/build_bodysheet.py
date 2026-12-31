"""Build the Gemini prompt for his body sheet (30 Dec): the model sheet has heads only, so nothing approved set his body.
Proportions are measured in head heights (top of hair to chin = 1 head) from the approved stills; see PROPORTIONS.md."""
import os, re, sys
from PIL import Image
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import rig
P=rig.P   # 31 Dec: the Middle set, under test
refs=[('Character head','library/character/1 Character head front.png'),('Model sheet','library/character/2 Model sheet clean.jpg'),
      ('Measured plan','layouts/Body sheet plan.png')]   # take 4: approved scenes dropped, they pulled the short arms back in
out=os.path.join(KIT,'build','body_sheet'); os.makedirs(out,exist_ok=True)
for f in os.listdir(out): os.remove(os.path.join(out,f))
for i,(n,p) in enumerate(refs):
    im=Image.open(os.path.join(KIT,p)).convert('RGBA'); bg=Image.new('RGBA',im.size,(255,255,255,255)); bg.alpha_composite(im)
    im=bg.convert('RGB'); im.thumbnail((1600,1600)); im.save(os.path.join(out,f'{i+1} {n}.jpg'),quality=90)
prompt=f"""Draw a model sheet of this man's body, from the top of his hair down to the middle of his thighs, so his body is drawn the same way in every scene.

The first attached image is his face and the second is his head model sheet: copy his face, hair, glasses and moustache exactly. Dress him as in every scene: a white collared shirt with the sleeves rolled to just below the elbow, a plain white apron over it from his chest to the middle of his thighs, its straps over his shoulders, plain trousers below, and a round watch on his left wrist. Broad shoulders, a deep chest and broad chunky hands with short wide fingers.

His proportions, in head heights (from the top of his hair to his chin is one head): his shoulders are {P['shoulders']} heads wide; his chest is {P['chest_w']} heads wide and {P['chest_d']} heads deep from front to back; his upper arm is {P['upper_arm']} heads long from shoulder to elbow; his forearm is {P['forearm']} heads long from elbow to wrist; each hand is {P['hand']} heads long from wrist to fingertip, and both hands are always the same size; from his chin down to his waist is {P['chin_waist']} heads. His forearm, from elbow to wrist, is almost as long as his upper arm, never short. With his arms hanging relaxed, as on a real man, his elbows are level with his waist, his wrists level with the top of his legs, and his fingertips reach the middle of his thighs, at the hem of his apron. The third attached image is a measured plan of the three views, drawn with exactly these proportions: copy from it his head size, shoulder width, torso length, arm and hand lengths and the pose of each view, exactly. Its grey shapes only mark him; never draw grey shapes. His head no bigger than in the plan, never big for his body; normal adult proportions, never a bodybuilder, never slim.

Three views of him side by side, left to right, all three at exactly the same size, each cut off at the middle of his thighs by the bottom of the sheet, each from the top of his hair to his chin about a fifth of the sheet's height, placed exactly as in the plan, with clear space between them:
1. Front view, standing upright, facing us, both arms hanging relaxed at his sides.
2. Three-quarter view, turned to our left, standing upright, both arms hanging relaxed.
3. Side view, facing our left, standing upright, his left arm, with the watch, hanging relaxed nearest us, showing the depth of his chest and back.

A calm, pleasant everyday expression in every view, eyes open. His everyday hair in every view.

Style: flat navy line art with white fill at the first image's line weight; navy and white only, no grey, shading or texture, on a pure flat green (#00FF00) background, 16:9. No counter, no props, no lettering, numbers or labels anywhere."""
open(os.path.join(out,'prompt.txt'),'w').write(prompt)
errs=[]
if re.search('[\u2013\u2014]',prompt): errs.append('em or en dash')
if re.search(r'\btongue\b',prompt,re.I): errs.append('tongue')
for o in ['first','second','third']:
    if o+' attached image' not in prompt and o not in prompt: errs.append(f'{o} attachment not referred to')
if errs: sys.exit('BUILD FAILED: '+', '.join(errs))
print('OK body_sheet:',len(refs),'attachments,',len(prompt.split()),'words'); [print('  ',f) for f in sorted(os.listdir(out))]
