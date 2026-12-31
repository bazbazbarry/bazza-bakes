"""Where Bazza meets the worktop, the app's own worktop line is the only line (Baz 31 Dec: no harsh line, no gap).
Gemini draws his body ending in its own stroke a couple of pixels above the counter. In the app that stroke sits just above the
worktop line, so the line looks thicker under him, and where it stops short a sliver of the red cabinets shows through.
For every column where his body (or anything standing behind the counter) ends at the worktop, this takes the bottom stroke away
and carries the colour above it down to just past the worktop, so the app's line meets the art cleanly. Props in front of the
counter (they carry on below it) are left alone.

  python3 tools/flush_worktop.py pose [pose ...]  # name the new or changed poses (a bare run would re-save, and re-compress, every image)
  python3 tools/flush_worktop.py --check          # reports, changes nothing (fails if any pose still has a seam)
"""
import re,sys,os,io
import numpy as np
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S=open(ROOT+'/index.html').read()
def poses():
    out={}
    fl=S[S.index('<div class="float">'):S.index('<div class="float">')+15000]
    for k,src in re.findall(r'class="bzpose (bz\w+)"[^>]*><div class="bzfig"><img src="/([^"?]+)',fl): out[k]=src
    m=re.search(r'NPFIG\s*=\s*\{(.*?)\};',S,re.S).group(1)
    for k,src in re.findall(r"(bz\w+):'<div class=\"bzfig\"><img src=\"/([^\"?]+)",m): out[k]=src
    return out
def still(src):
    m=re.search(r'src="/'+re.escape(src)+r'[^"]*" data-still="/([^"?]+)',S)
    return m.group(1) if m else None
def bump(paths):
    """New ?v= on every changed file, so phones fetch the new art."""
    t=open(ROOT+'/index.html').read()
    for p in paths:
        def r(m): return '/'+p+'?v='+str(int(m.group(1) or 1)+1)
        t=re.sub(r'/'+re.escape(p)+r'(?:\?v=(\d+))?(?=["\\])',r,t)
    open(ROOT+'/index.html','w').write(t)
def mb(k):
    v=re.findall(r'\.'+k+r' \.bzfig\{margin-bottom:-([\d.]+)%',S)
    return float(v[-1]) if v else None
UP,DOWN=14,10   # his edge may stop up to UP px above the worktop row, or Gemini's own counter stroke run DOWN px below it
def fix(A,rc,write=True):
    """A: RGBA uint8 array. rc: image row of the top of the app's worktop line. Returns (array, columns fixed, seam px).
    seam: in the columns where he rests on the counter, the median number of rows between the art's own edge and the worktop
    line that are not plain body colour (a stroke, a gap, or art hanging over the line). 0 means the line meets him cleanly."""
    A=A.copy();H,W=A.shape[:2];al=A[...,3]>60;lum=A[...,:3].mean(2)
    fixed=0;seams=[]
    for x in range(W):
        if rc+DOWN+3<H and al[rc+DOWN+1:rc+DOWN+4,x].any(): continue      # carries on below: a prop in front of the counter
        op=np.where(al[rc-UP:rc+DOWN+1,x])[0]
        if not op.size: continue
        bot=rc-UP+op.max()
        if not al[max(0,rc-UP-12):rc-UP,x].all(): continue                # not a body resting here (a hand, a thin edge)
        y=bot;run=0
        while y>0 and lum[y,x]<232 and al[y,x] and run<12: y-=1;run+=1   # dark or grey: Gemini's stroke, or its faint remains
        light=lum[y,x]>=232 and run<=10
        top=y+1 if light else bot+1                                    # first row to repaint
        seam=max(0,(rc+1)-top)+max(0,bot-(rc+1))+(0 if light else 0)
        seams.append(seam if light or bot!=rc+1 else 0)
        if not write: continue
        src=A[y,x].copy() if light else A[min(bot,rc+1),x].copy();src[3]=255
        A[min(top,rc+2):rc+2,x]=src                                      # body colour down to just past the top of the line
        A[rc+2:rc+DOWN+3,x,3]=0                                         # nothing of his own below the line
        fixed+=1
    return A,fixed,(int(np.median(seams)) if seams else 0)
def frames(path):
    im=Image.open(path);out=[]
    try:
        while True: out.append((im.convert('RGBA').copy(),im.info.get('duration',80)));im.seek(im.tell()+1)
    except EOFError: pass
    return out
if __name__=='__main__':
    check='--check' in sys.argv;want=[a for a in sys.argv[1:] if not a.startswith('--')]
    if not check and not want: sys.exit('name the poses to flush, e.g. flush_worktop.py bzback (a bare run re-saves every image)')
    P=poses();bad=[];changed=[]
    jobs=[]
    for k,src in sorted(P.items()):
        jobs.append((k,src))
        if still(src) and still(src)!=src: jobs.append((k,still(src)))
    for k,src in jobs:
        if want and k not in want: continue
        m=mb(k)
        if m is None: print(k,'no worktop setting');continue
        path=os.path.join(ROOT,src);fr=frames(path);W,H=fr[0][0].size
        rc=int(round(H-m/100*W))
        news=[];tot=0;worst=0
        for im,dur in fr:
            A0=np.array(im);A,n,w=fix(A0,rc,write=not check);news.append((Image.fromarray(A),dur));tot+=int((A!=A0).any());worst=max(worst,w)
        print(f'{k:10s} {src:28s} worktop row {rc:4d}  seam up to {worst:2d}px  columns fixed {tot}{" ("+str(len(fr))+" frames)" if len(fr)>1 else ""}')
        if check and worst>1: bad.append(k)
        if not check and tot:
            if len(news)>1:
                news[0][0].save(path,save_all=True,append_images=[f for f,_ in news[1:]],duration=[d for _,d in news],loop=0,quality=62,method=4)   # about the size of the originals
            else: news[0][0].save(path)
            changed.append(src)
    if changed and not check: bump(sorted(set(changed)));print('new versions for',len(set(changed)),'files')
    if check: print('seams left:',bad or 'none');sys.exit(1 if bad else 0)
