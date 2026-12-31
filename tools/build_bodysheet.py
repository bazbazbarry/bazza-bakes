"""Build the Gemini prompt for his body sheet (30 Dec): the model sheet has heads only, so nothing approved set his body.
Proportions are measured in head heights (top of hair to chin = 1 head) from the approved stills; see PROPORTIONS.md."""
import os, re, sys
from PIL import Image
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P={'shoulders':1.35,'chest_w':1.15,'chest_d':0.6,'upper_arm':1.0,'forearm':0.95,'hand':0.5,'chin_waist':1.5}
refs=[('Character head','library/character/1 Character head front.png'),('Model sheet','library/character/2 Model sheet clean.jpg'),
      ('Approved body 1','library/approved-scenes/Wiping the counter.jpeg'),('Approved body 2','library/approved-scenes/Is it done.jpeg'),
      ('Approved body 3','library/approved-scenes/Reading a therapy book.jpeg'),('Measured plan','layouts/Body sheet plan.png')]
out=os.path.join(KIT,'build','body_sheet'); os.makedirs(out,exist_ok=True)
for f in os.listdir(out): os.remove(os.path.join(out,f))
for i,(n,p) in enumerate(refs):
    im=Image.open(os.path.join(KIT,p)).convert('RGBA'); bg=Image.new('RGBA',im.size,(255,255,255,255)); bg.alpha_composite(im)
    im=bg.convert('RGB'); im.thumbnail((1600,1600)); im.save(os.path.join(out,f'{i+1} {n}.jpg'),quality=90)
prompt=f"""Draw a model sheet of this man's body, from the top of his hair down to his waist, so his body is drawn the same way in every scene.

The first attached image is his face and the second is his head model sheet: copy his face, hair, glasses and moustache exactly. The third, fourth and fifth attached images are approved drawings of him in scenes: copy his body exactly as drawn there, the same build, broad shoulders, deep chest, arms, broad chunky hands with short wide fingers, rolled-up collared shirt, apron and the watch on his left wrist. Use those scenes for his body only, never their props, poses or counter.

His proportions, measured from those approved drawings, in head heights (from the top of his hair to his chin is one head): his shoulders are {P['shoulders']} heads wide; his chest is {P['chest_w']} heads wide and {P['chest_d']} heads deep from front to back; his upper arm is {P['upper_arm']} head long from shoulder to elbow; his forearm is {P['forearm']} head long from elbow to wrist; each hand is {P['hand']} head long from wrist to fingertip, and both hands are always the same size; from his chin down to his waist is {P['chin_waist']} heads. The sixth attached image is a measured plan of the four views, drawn with exactly these proportions: copy from it his head size, shoulder width, torso length, arm and hand lengths and the pose of each view, exactly. Its grey shapes only mark him; never draw grey shapes. Normal adult proportions for this character, never a bodybuilder, never slim, never long-armed or short-armed, and his hands as big as in the approved drawings.

Four views of him side by side, left to right, each cut off at the waist by the bottom of its view, all four at exactly the same size, each from the top of his hair to his chin about a fifth of the sheet's height, placed exactly as in the plan, with clear space between them:
1. Front view, standing upright, facing us, both arms relaxed and slightly bent, hands resting in front of him at waist height.
2. Three-quarter view, turned to our left, standing upright, arms relaxed.
3. Side view, facing our left, standing upright, arms relaxed, showing the depth of his chest and back.
4. Three-quarter view, turned to our left, leaning forward from the waist, his right arm reaching forward and slightly down as if to pick something up, his left hand, with the watch, resting at waist height.

A calm, pleasant everyday expression in every view, eyes open, never looking strained. His everyday hair in every view.

Style: flat navy line art with white fill at the first image's line weight; navy and white only, no grey, shading or texture, on a pure flat green (#00FF00) background, 16:9. No counter, no props, no lettering, numbers or labels anywhere."""
open(os.path.join(out,'prompt.txt'),'w').write(prompt)
errs=[]
if re.search('[\u2013\u2014]',prompt): errs.append('em or en dash')
if re.search(r'\btongue\b',prompt,re.I): errs.append('tongue')
for o in ['first','second','third','fourth','fifth','sixth']:
    if o+' attached image' not in prompt and o not in prompt: errs.append(f'{o} attachment not referred to')
if errs: sys.exit('BUILD FAILED: '+', '.join(errs))
print('OK body_sheet:',len(refs),'attachments,',len(prompt.split()),'words'); [print('  ',f) for f in sorted(os.listdir(out))]
