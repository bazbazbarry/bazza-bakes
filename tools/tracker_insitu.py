"""The tracker's journey map shows each live frame in situ (2 Jan, Baz: 'see the images roughly in situ').
Re-run after any pose goes live or is resized:  python3 tools/tracker_insitu.py   -> /home/claude/tracker/a/in<n>.webp
Each is the real app page at 375 with that pose, cropped to the kitchen; #8 is the home screen. Then update the tracker artifact.
Add a new live pose to NP here, to INS and the journey list J in the tracker's script."""
import sys,os; APP='/home/claude/bazza-bakes'; os.chdir(APP+'/check'); sys.path.insert(0,'.')
from harness import *
import states as ST
from PIL import Image
NP={1:'bzfeed',2:'bzrise',3:'bznight',42:'bzback',4:'bzfloat',5:'bzrest',6:'bzsalt',10:'bzshape',11:'bzpeek',12:'bztimer',13:'bzsmell',14:'bzscore',15:'bzlidoff',24:'bzchess',25:'bzsleep',26:'bzcritic',30:'bzscrape',31:'bzpaper',32:'bzday1',33:'bzday2',34:'bzbin',35:'bzpong',40:'bzkill',37:'bzfold1',38:'bzfold2',39:'bzfold3',16:'bzdone2',17:'bzcool2',18:'bzcut2',19:'bzbite',21:'bzwipe',22:'bzbook',27:'bzdisco'}
force=lambda k:(lambda pg,b:(pg.clock.run_for(300),pg.evaluate(f"()=>{{document.querySelector('#proj').setAttribute('data-np','{k}');window.scrollTo(0,0)}}")))
jobs=[(f'ins_{n}',ST.at('mix',5),NOW,force(k)) for n,k in NP.items()]+[('ins_8',ST.S['H_gap'][0],NOW,lambda pg,b:pg.evaluate("location.hash=''"))]
run(jobs,size=(375,812))
for n in list(NP)+[8]:
    f=f'out/ins_{n}.png';im=Image.open(f).convert('RGB');box=(0,40,750,580) if n==8 else (0,0,750,540)
    im.crop(box).resize((375,270),Image.LANCZOS).save(f'/home/claude/tracker/a/in{n}.webp',quality=80);os.remove(f)
print('in situ frames:',len(NP)+1)
