"""Render a still as it sits in the app at the tracker scale (a 375 screen at 3x, worktop at row 737) for prop checks.
  python3 tools/app_render.py <still> <hm> <out.png> [--cx css]"""
import sys,json,subprocess
from PIL import Image
src,hm,out=sys.argv[1],sys.argv[2],sys.argv[3]; extra=sys.argv[4:]
r=subprocess.run(['python3','/home/claude/posekit/tools/app_cut.py',src,'/tmp/_cut.png','--hm',hm]+extra,capture_output=True,text=True).stdout.strip().splitlines()[-1]
c=json.loads(r)['css']; S=3; SW=375*S; SH=round(SW*0.78); WT=round(SH*0.84)
im=Image.open('/tmp/_cut.png').convert('RGBA'); pw=311*S*c['width']/100; x=32*S+311*S*c['left']/100; h=pw*im.height/im.width; below=11.111/100*pw
cv=Image.new('RGB',(SW,SH),(0,255,0)); cv.paste((255,0,255),(0,WT,SW,SH)); im=im.resize((round(pw),round(h)),Image.LANCZOS); cv.paste(im,(round(x),round(WT+below-h)),im)
cv.save(out); print(json.dumps(c))
