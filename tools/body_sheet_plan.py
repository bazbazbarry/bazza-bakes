"""Measured plan for the body sheet: three upright views posed on tools/rig.py at P (31 Dec: the Middle set).
Cut at mid-thigh, because relaxed arms hang to mid-thigh. The lean is tested in the #22 rerun, not here."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import rig
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
im=Image.new('RGB',(1920,1080),(0,255,0)); d=ImageDraw.Draw(im); H=240; Y=800   # Y = waist
j=rig.figure(d,(380,Y),H,'front')                                  # 1 front, arms hanging relaxed
rig.arm(d,j['ls'],H,-7,-2); rig.arm(d,j['rs'],H,7,2,watch=True)
j=rig.figure(d,(980,Y),H,'three_quarter',turn_face=1)              # 2 three-quarter, turned to our left
rig.arm(d,j['ls'],H,3,8); rig.arm(d,j['rs'],H,-3,-6,watch=True)
j=rig.figure(d,(1560,Y),H,'side',turn_face=1.8)                    # 3 side, facing our left
rig.arm(d,j['rs'],H,-4,-10,watch=True)
im.save(os.path.join(KIT,'layouts','Body sheet plan.png')); print('ok')
