"""The frame audit (2 Jan, Baz: "I don't want that to appear like 6 times in the same journey ... ideally shown once").
Opens every state in the app's check/states.py, records the Bazza frame actually showing, and the moment it belongs to.
  python3 tools/pose_audit.py   (run from anywhere; the app is /home/claude/bazza-bakes) -> /tmp/poseaudit.json
Then group by frame: a frame covering more than one moment (type, next step, due or waiting) is a repeat.
Home cards mirror their page, so they are not a second moment; home "Fancy a loaf?" is.
"""
import sys,os,json; os.chdir('/home/claude/bazza-bakes/check'); sys.path.insert(0,'.')
from harness import *
import states as ST
PROBE=r"""()=>{const home=!location.hash||location.hash==='#'||location.hash==='#home';
 const vis=e=>{if(!e)return false;const r=e.getBoundingClientRect();return r.width>20&&r.height>20&&getComputedStyle(e).display!=='none'&&getComputedStyle(e).visibility!=='hidden'};
 const sel=home?'#home .hcard .bzpose':'#proj .bzpose';
 const poses=[...document.querySelectorAll(sel)].filter(e=>vis(e)&&!e.closest('[hidden]')).map(e=>[...e.classList].find(c=>c.startsWith('bz')&&c!=='bzpose'));
 const sheet=!document.querySelector('#sheet')||getComputedStyle(document.querySelector('#sheet')).transform;
 const info=window.__ev("(()=>{const p=cur&&byId(cur);if(!p)return null;const r=plan(p),nx=r.nx,now=Date.now();return {type:p.type,nx:nx&&nx.id,due:!!(nx&&nx.time<=now),out:!!p.outcome,ask:document.querySelector('#proj').classList.contains('asking'),h:(document.querySelector('#nowH')||{}).textContent}})()");
 const lab=home?[...document.querySelectorAll('#home .hcard .htitle')].map(e=>e.textContent).slice(0,1):null;
 return JSON.stringify({home,poses,info,lab})}"""
OUT={}
def wrap(k,fn):
    def f(pg,b):
        r=fn(pg,b) if fn else None
        pg.clock.run_for(800)
        try: OUT[k]=json.loads(pg.evaluate(PROBE))
        except Exception as e: OUT[k]={'err':str(e)}
        return r
    return f
names=list(ST.S)
run([(k,ST.S[k][0],NOW,wrap(k,ST.S[k][1])) for k in names],size=(375,812))
json.dump(OUT,open('/tmp/poseaudit.json','w'),indent=0)
print(len(OUT),'states')

import collections
by=collections.defaultdict(set)
for k,v in OUT.items():
    if 'err' in v or not v.get('poses'): continue
    i=v['info'] or {}; m=(i.get('type'),i.get('nx'),'due' if i.get('due') else 'wait','done' if i.get('out') else '')
    if i.get('type') is None and v['home'] and v['poses'][0]!='bzwait': continue   # home cards mirror their page
    by[v['poses'][0]].add(m)
for p,ms in sorted(by.items(),key=lambda x:-len(x[1])):
    if len(ms)>1: print(f'{p:10s} {len(ms)} moments: '+'; '.join(':'.join(str(x) for x in m if x) for m in sorted(ms,key=str)))
