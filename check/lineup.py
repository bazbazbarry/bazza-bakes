"""The same-kitchen test. Puts every Bazza pose, one after another, into the same screen at the base phone
width (375) and photographs the kitchen. Usage: python3 check/lineup.py [pose classes...]
Writes check/out/lineup/<pose>.png (the top of the screen, worktop included) and check/out/lineup.png (a sheet)."""
import sys,os,re,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import harness,states
from PIL import Image,ImageDraw
ROOT=harness.ROOT;OUT=os.path.join(harness.OUT,'lineup');os.makedirs(OUT,exist_ok=True)
s=open(ROOT+'/index.html').read()
ALL=sorted(set(re.findall(r'class="bzpose (bz\w+)"',s)))
want=sys.argv[1:] or ALL
TOP=330   # css px of screen kept: the stage and the worktop
info={}
def shoot(pg,b):
    for k in want:
        pg.evaluate("""k=>{const p=document.getElementById('proj');p.dataset.np=k;setTable();}""",k)
        pg.wait_for_timeout(200)
        r=pg.evaluate("""k=>{const e=document.querySelector('#proj .'+k+' img');const f=document.querySelector('#proj .float');
          if(!e)return null;const a=e.getBoundingClientRect(),c=f.getBoundingClientRect();return {x:a.left,y:a.top+scrollY,w:a.width,h:a.height,line:c.top+scrollY,nw:e.naturalWidth,nh:e.naturalHeight,src:e.getAttribute('src')}}""",k)
        info[k]=r
        pg.screenshot(path=f'{OUT}/{k}.png',clip=dict(x=0,y=0,width=375,height=TOP))
harness.run([('lineup_base',states.at('f3',90,nightOK=1),harness.NOW,shoot)],size=(375,812))
json.dump(info,open(OUT+'/info.json','w'),indent=1)
# sheet: 4 across, with the worktop line marked
ims=[(k,Image.open(f'{OUT}/{k}.png')) for k in want if os.path.exists(f'{OUT}/{k}.png')]
cols=4;tw,th=375,TOP;sheet=Image.new('RGB',(cols*(tw+10),((len(ims)+cols-1)//cols)*(th+24)),(255,255,255))
d=ImageDraw.Draw(sheet)
for i,(k,im) in enumerate(ims):
    x,y=(i%cols)*(tw+10),(i//cols)*(th+24);sheet.paste(im.resize((tw,th)),(x,y+20));d.text((x+4,y+4),k,fill=(0,0,0))
sheet.save(harness.OUT+'/lineup.png');print(len(ims),'poses',harness.ERR)
