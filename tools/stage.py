"""THE STAGE: one kitchen, one Bazza (Baz 31 Dec: 'one size that everything is based on, the same kitchen').
Every pose shows his head at the same size on the phone: hair top (main mass) to the bottom of his moustache = 69 css px on a
375 px screen, 18.4% of the screen width, so it holds at every width. The worktop is already one line for every screen.

  python3 check/lineup.py                 # photograph every pose in the same kitchen (writes check/out/lineup/info.json)
  python3 tools/stage.py                  # report: each pose's head against the standard, and whether it fits the stage
  python3 tools/stage.py --apply [poses]  # resize those poses to the standard (keeps each one centred where it is)
  python3 tools/stage.py --check          # fails if any pose is more than 6% off, or spills off the stage
Each image's head is measured once and kept in check/stage.json ('hm', image px). A new image is measured before it goes in.
"""
import json,re,sys,os
import numpy as np
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ST=json.load(open(ROOT+'/check/stage.json'));TARGET=ST['_target_css_at_375']
TOL=ST.get('_tolerance',0.06); SCREEN=375; TOPMIN=8          # art may not rise into the top 8 css px of the screen
def content(src,nw):
    p=ROOT+src
    if p.endswith('.webp'):
        m=re.search(r'src="'+re.escape(src)+r'[^"]*" data-still="([^"?]+)',open(ROOT+'/index.html').read())
        if m: p=ROOT+m.group(1)
    a=np.array(Image.open(p).convert('RGBA'))[...,3]>40
    xs=np.where(a.any(0))[0];ys=np.where(a.any(1))[0]
    return xs.min(),xs.max()+1,ys.min()
def _alpha(src):
    p=ROOT+src
    if p.endswith('.webp'):
        m=re.search(r'src="'+re.escape(src)+r'[^"]*" data-still="([^"?]+)',open(ROOT+'/index.html').read())
        if m: p=ROOT+m.group(1)
    return np.array(Image.open(p).convert('RGBA'))[...,3]>60
def run(apply=False,want=None,check=False):
    s=open(ROOT+'/index.html').read();info=json.load(open(ROOT+'/check/out/lineup/info.json'));bad=[]
    print(f'{"pose":9s} {"head":>5s} {"vs std":>7s}  {"after":>22s}  fits')
    for k,v in ST.items():
        if k.startswith('_') or (want and k not in want): continue
        i=info.get(k)
        if not i: print(k,'not in the lineup');continue
        m=re.findall(r'\.'+k+r'\{(?:left:([-\d.]+)%(?:!important)?;)?width:([\d.]+)%',s)
        if not m: print(k,'no width rule');continue
        L,Wp=float(m[-1][0] or 0),float(m[-1][1]);base=i['w']/(Wp/100);L0=i['x']-L/100*base
        cur=v['hm']*i['w']/i['nw'];f=TARGET/cur
        w2=i['w']*f;x2=i['x']+(i['w']-w2)/2;W2=Wp*f;L2=(x2-L0)/base*100
        cx0,cx1,cy0=content(v['src'],i['nw']);sc=w2/i['nw']
        left=x2+cx0*sc;right=x2+cx1*sc;mbp=float(re.findall(r'\.'+k+r' \.bzfig\{margin-bottom:-([\d.]+)%',s)[-1])
        above=(i['nh']-mbp/100*i['nw']-cy0)*sc;top=i['line']-2-above
        if v.get('bleed')=='left': left=max(left,0)   # art that runs off the left edge on purpose
        if v.get('bleed')=='right': right=min(right,SCREEN)   # or the right edge (#25, Baz 31 Dec)
        fits=left>=-0.5 and right<=SCREEN+0.5 and top>=TOPMIN
        note='' if fits else 'spills: '+ ' '.join(x for x in [f'left {left:.0f}' if left<-0.5 else '',f'right {right:.0f}' if right>SCREEN+.5 else '',f'top {top:.0f}' if top<TOPMIN else ''] if x)
        # the nav buttons (back and menu, top 30 to 75 css): his art may not reach up under them (#26, 31 Dec)
        al=_alpha(v['src']);tops=al.argmax(0);cs=np.where(al.any(0))[0]
        for bx0,bx1 in ((16,96),(279,359)):
            hit=[c for c in cs if bx0<=x2+c*sc<=bx1 and top+(tops[c]-cy0)*sc<78]
            if hit: note+=f' (reaches under the nav button at x {x2+hit[0]*sc:.0f}: allowed, Baz 31 Dec)'
        off=cur/TARGET-1
        if 'bowl' in v:
            br=v['bowl']/v['hm']/ST['_bowl_ratio']-1
            note+=f'  bowl {br:+.0%}'+(' TOO BIG' if br>0.08 else ' TOO SMALL' if br<-0.08 else '')
            if check and abs(br)>0.08: bad.append(k+' bowl')
        print(f'{k:9s} {cur:5.0f} {off:+7.0%}  left {L2:6.2f}% width {W2:6.2f}%  {"yes" if fits else "NO"} {note}')
        if check and (abs(off)>TOL): bad.append(k)
        if apply and abs(off)>0.03:   # readings are good to about 3%: smaller differences are left alone
            if not fits: print('   not applied: it would not fit the stage at the standard size; it needs a new layout'); continue
            rule=f'.{k}{{left:{L2:.3f}%!important;width:{W2:.3f}%!important}}'
            s=s.replace('<style id="counter">',f'<style id="counter">\n{rule}   /* THE STAGE: head at the standard size (tools/stage.py) */',1) if False else s
            s=re.sub(r'(\.'+k+r'\{)(?:left:[-\d.]+%(?:!important)?;)?width:[\d.]+%(!important)?(\})',lambda mm:rule,s)
    if apply: open(ROOT+'/index.html','w').write(s)
    if check: print('off the standard:',bad or 'none');sys.exit(1 if bad else 0)
if __name__=='__main__':
    a=sys.argv[1:];run(apply='--apply' in a,want=[x for x in a if not x.startswith('--')] or None,check='--check' in a)
