"""Measures every page and sheet against THE SYSTEM (see the last style block in index.html, and CLAUDE.md).
   python3 check/check.py            every state at 375, 393 and 430 wide
   python3 check/check.py home due   just these"""
import sys,os,json,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from harness import *
from states import S
import numpy as np
from PIL import Image
JS=r"""()=>{
 const vis=e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);if(r.width<2||r.height<2||c.visibility==='hidden'||+c.opacity<.05)return null;for(let p=e;p;p=p.parentElement){const d=getComputedStyle(p);if(d.display==='none'||d.visibility==='hidden'||+d.opacity<.05)return null}return r};
 const out={t:[],b:[],l:[]};
 const W=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;const seen=new Set();
 while(n=W.nextNode()){if(!n.data.trim())continue;const e=n.parentElement;if(seen.has(e)||e.closest('svg,script,style,noscript'))continue;seen.add(e);if(!vis(e))continue;const g=document.createRange();g.selectNodeContents(e);const r=g.getBoundingClientRect(),c=getComputedStyle(e);
   const hit=document.elementFromPoint(Math.min(innerWidth-2,Math.max(1,r.left+r.width/2)),Math.max(1,Math.min(innerHeight-2,r.top+r.height/2)));if(r.top<innerHeight&&r.top>=0&&hit&&!(hit===e||e.contains(hit)||hit.contains(e)))continue;
   out.t.push([e.textContent.trim().slice(0,28),+r.left.toFixed(1),+r.top.toFixed(1),+(innerWidth-r.right).toFixed(1),+r.bottom.toFixed(1),c.fontFamily.split(',')[0].replace(/"/g,''),parseFloat(c.fontSize),c.fontWeight,c.color,(e.id?'#'+e.id:'')+'.'+(e.className||e.parentElement.className||e.tagName)])}
 for(const e of document.querySelectorAll('button,a,input,select')){const r=vis(e);if(!r)continue;const hit=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);if(r.top<innerHeight&&r.top>=0&&hit&&!(hit===e||e.contains(hit)))continue;const c=getComputedStyle(e);out.b.push([(e.textContent||e.getAttribute('aria-label')||'').trim().slice(0,24)||'['+(e.getAttribute('aria-label')||e.id)+']',+r.left.toFixed(1),+(innerWidth-r.right).toFixed(1),+r.top.toFixed(1),+r.height.toFixed(1),+r.width.toFixed(1),c.borderRadius,c.backgroundColor,c.color,c.fontSize+' '+c.fontWeight,c.borderTopWidth+' '+c.borderTopColor,(e.id?'#'+e.id:'')+'.'+e.className])}
 return JSON.stringify(out)}"""

JS_PAGE="""()=>{const R=s=>{const e=[...document.querySelectorAll(s)].find(e=>e.offsetParent&&getComputedStyle(e).display!=='none');return e?e.getBoundingClientRect():null},b=x=>x&&[x.top+scrollY,x.bottom+scrollY];
 const sheet=[...document.querySelectorAll('#sheet,#planS,#aboutP,.about,#yay')].some(e=>e.offsetParent!==null||(!e.hidden&&getComputedStyle(e).display!=='none'&&e.getBoundingClientRect().height>0));
 const clip=[...document.querySelectorAll('button,a,b,span,p,h1,h2,h3,li')].filter(e=>e.offsetParent&&!e.closest('svg,#recentList,.bbx')&&e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflowX!=='visible'&&e.textContent.trim()).map(e=>e.textContent.trim().slice(0,30));
 const tight=[...document.querySelectorAll('button')].filter(e=>{if(!e.offsetParent||!e.textContent.trim())return false;const g=document.createRange();g.selectNodeContents(e);const r=g.getBoundingClientRect(),q=e.getBoundingClientRect();return r.right>q.right+1||r.left<q.left-1}).map(e=>e.textContent.trim().slice(0,30));
 return JSON.stringify({w:innerWidth,sw:document.documentElement.scrollWidth,sheet,clip,tight,start:(()=>{const v=e=>e&&e.offsetParent&&getComputedStyle(e).display!=='none',q=s=>[...document.querySelectorAll(s)].find(v),g=e=>{if(!e)return null;const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().top+scrollY};return[g(q('#proj #nowBox .lab')||q('#proj #night .lab')),g(q('#proj #night .nh')||q('#proj #nowH'))]})()})}"""
SIZES={'Fraunces':{120,80,72,42,40,32,26,23,19,15,13},'Figtree':{26,20,18,17,15,13}}   # 72 the time picker, 40 the greeting, 23 and 32 units beside a number, 15 and 13 times and captions in lists
DOT={'Do this now','Take a look','Quick question'}
RES={}
def wrap(k,fn):
    def g(pg,b):
        pg.set_default_timeout(3000)
        try:
            if fn:fn(pg,b)
        except BaseException as e:RES[k]={'skip':str(e).split('\n')[0]};return
        pg.clock.run_for(900);RES[k]={**json.loads(pg.evaluate(JS)),**json.loads(pg.evaluate(JS_PAGE))}
    return g
def rows(name):
    """Between two full-width rules on Home, is the space above the content the same as below, as drawn?"""
    im=np.asarray(Image.open(f'{OUT}/{name}.png').convert('RGB')).astype(int);h,w,_=im.shape;bg=im[-6,6];x0,x1=int(w*32/(w/2)/2*1)*2+4,0
    x0=68;x1=w-68;ink=abs(im[:,x0:x1]-bg).sum(2)>24;f=ink.mean(1);L=[]
    for y in range(int(h*.33),h):
        if f[y]>.97 and not(f[max(0,y-6)]>.97 or f[min(h-1,y+6)]>.97):
            if L and y-L[-1][1]<=3:L[-1][1]=y
            else:L.append([y,y])
    out=[]
    for a,b in zip(L,L[1:]):
        s=ink[a[1]+2:b[0]-1].copy()
        if not 60<len(s)<260:continue
        s[:,s.mean(0)>.9]=False;r=np.where(s.any(1))[0]
        if len(r)<6:continue
        u,d=(r[0]+2)/2,(len(s)-r[-1])/2
        if abs(u-d)>3:out.append(f'row at {a[1]//2}: {u:.0f} above, {d:.0f} below')
    return out
def judge(k,v):
    p=[]
    if v.get('skip'):return ['could not reach it: '+v['skip'][:90]]
    if ERR.get(k):p.append('page error: '+ERR[k][0][:120])
    if v['sw']>v['w']:p.append(f"scrolls sideways by {v['sw']-v['w']}px")
    for t in v['t']:
        fam,size,wt=t[5],t[6],t[7]
        if size==0:continue
        if fam not in SIZES:p.append(f'{t[0]!r} is set in {fam}');continue
        if not any(abs(size-x)<.6 for x in SIZES[fam]):p.append(f'{t[0]!r} is {fam} {size}px, not on the scale')
        if fam=='Fraunces' and size in(42,32,26,19) and wt not in('700',):p.append(f'{t[0]!r} is a heading at weight {wt}')
        if '\u2014' in t[0]:p.append(f'{t[0]!r} has an em dash')
        if t[3]<12 and t[1]>=0 and 'rcap' not in t[9]:p.append(f'{t[0]!r} runs to {t[3]:.0f}px from the edge')
    edge=24 if v['sheet'] else 32
    for b in v['b']:
        if b[5]>.7*v['w'] and b[6]=='999px':
            if abs(b[4]-60)>1 and 'del' not in b[11]:p.append(f'button {b[0]!r} is {b[4]}px tall, not 60')
            if abs(b[1]-edge)>1 and abs(b[1]-32)>1:p.append(f'button {b[0]!r} starts {b[1]}px in, not {edge}')
    big=sorted([b for b in v['b'] if b[5]>.7*v['w'] and b[6] not in('0px',)],key=lambda b:b[3])
    p+=[f'{m[0]!r} and {n[0]!r} are only {n[3]-m[3]-m[4]:.0f}px apart' for m,n in zip(big,big[1:]) if -1<n[3]-m[3]-m[4]<8]
    red={b[0] for b in v['b'] if b[5]>.7*v['w'] and b[7]=='rgb(228, 85, 63)'}
    if len(red)>1:p.append(f'{len(red)} tomato buttons on one page: {sorted(red)}')
    p+= [f'{c!r} is cut off' for c in v['clip']]+[f'{c!r} is wider than its button' for c in v['tight']]
    if v['start'][1] and not v['sheet']:   # every page's words start in the same place below the counter
        im=np.asarray(Image.open(f'{OUT}/{k}.png').convert('RGB')).astype(int);d=(abs(im[:,:40]-[27,33,69]).sum(2)<60).mean(1);y=[i for i in range(200,900) if d[i]>.9]
        if y:
            c=y[-1]/2;l,t=v['start'];at=v['w']*.1025   # the drawing grows with the phone, and the gap below it with that
            if l and abs(l-c-at)>2:p.append(f'label starts {l-c:.0f}px below the counter, not {at:.0f}')
            want=at+16 if l else v['w']*.097
            if abs(t-c-want)>2:p.append(f'title starts {t-c:.0f}px below the counter, not {want:.0f}')
    return p
if __name__=='__main__':
    want=[a for a in sys.argv[1:] if not a.isdigit()] or list(S);W=[int(a) for a in sys.argv[1:] if a.isdigit()] or [375,393,430];bad=collections.OrderedDict()
    for w in W:
        RES.clear();ERR.clear();run([(k,S[k][0],NOW,wrap(k,S[k][1])) for k in want],(w,932))
        for k in want:
            p=judge(k,RES[k])
            if k in('home','x_recent','x_comm','h2') or k.startswith('H_'):p+=rows(k)
            for x in dict.fromkeys(p):bad.setdefault(x,[]).append(f'{k}@{w}')
    for x,k in bad.items():print(f'  {x}   ({len(k)}: {", ".join(k[:3])}{"…" if len(k)>3 else ""})')
    print(f'{len(want)} states x {len(W)} widths: '+('every one follows the system' if not bad else f'{len(bad)} things to fix'));sys.exit(bool(bad))
