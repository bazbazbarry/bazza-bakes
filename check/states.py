"""Every page and sheet the app can show, as (saved state, what to tap). New page or state? Add it here."""
from harness import *
from PIL import Image
import sys
H=3600000
order=['feed','mix','salt','f1','f2','f3','pre','shape','heat','bake','lid','off','cool']
def at(last,mins,**k):
    i=order.index(last);n=int(NOW.timestamp()*1000)
    log={s:n-(i-j)*40*60000-mins*60000 for j,s in enumerate(order[:i+1])}
    return state(last=last,at=log[last],log=log,tl=[dict(t=log['feed'],v=25)],**k)
click=lambda sel:(lambda pg,b:pg.locator(sel).first.click())
def fix(pg,b):
    pg.locator('[data-nfix]').click();pg.clock.run_for(600);p=[x for x in b['data']['projects'] if x['id']=='l1'][0];return p.get('tl'),p.get('cool')
def home(pg,b):pg.evaluate("location.hash=''")

P=lambda b:[x for x in b['data']['projects'] if x['id']=='l1'][0]
def seq(*sels):
    def f(pg,b):
        for s in sels:click(s)(pg,b);pg.clock.run_for(500)
        p=P(b);return {k:p.get(k) for k in('last','extra','cool','route','bakeAt','flavour','nightOK','byT')},(p.get('tl') or [])[-2:]
    return f
nn=int(NOW.timestamp()*1000)
def LEG():   # as his kitchen was: false feeds from abandoned loaves on the starter
    s=state(last='feed',at=ms(18,40),log={'feed':ms(18,40)},outcome={'r':'abandoned'});st=s['projects'][0]
    st.update(last='feed',at=ms(18,40),log={'feed':ms(18,40)},feeds=[ms(21,42,22),ms(9,0,25),ms(18,40)],kept=True);s['projects'].append(dict(s['projects'][1],id='ab',log={'feed':ms(9,0,25)},outcome={'r':'abandoned'}));return s
def STD():
    s=state(last='cut',outcome={'r':'good'},log={});s['projects'][0].update(at=ms(9,0,18),log={'feed':ms(8,0,18),'fridge':ms(9,0,18)});return s
def STR():
    s=state(last='cut',outcome={'r':'good'},log={});s['projects'][0].update(last='feed',at=ms(18,50),log={'feed':ms(18,50)});return s
def WK():
    s=state(last=None,log={},tl=[]);s['projects'][0].update(at=ms(23,12,22),log={'feed':ms(21,42,22),'fridge':ms(23,12,22)});return s
def FR():
    s=state(last=None,log={},tl=[]);st=s['projects'][0];st.update(last='feed',at=ms(18,44),log={'feed':ms(18,44)},feeds=[ms(21,42,22),ms(9,0,25),ms(18,44)]);s['projects'].append(dict(s['projects'][1],id='ab',log={'feed':ms(9,0,25)},outcome={'r':'abandoned'}));return s
due=state(at=nn-12*H,log={'feed':nn-12*H},tl=[])
# 2 Jan: a starter left a long time (Baz away two weeks). A = leftovers fed and back in the fridge; B = "back in the fridge" never tapped
DAY=864e5
def BAKED(days,case='A',planned=False):
    s=state(last='cool',outcome={'r':'good'}); l=s['projects'][1]; t0=nn-int(days*DAY)-30*H
    steps=['feed','mix','salt','f1','f2','f3','pre','shape','heat','bake','lid','off','cool']; gaps=[0,300,60,30,30,30,120,30,600,60,25,30,45]
    l['log']={};t=t0
    for k,g in zip(steps,gaps): t+=g*60000; l['log'][k]=t
    l['at']=t; l['created']=t0-H; l['tl']=[]
    st=s['projects'][0]; mix=l['log']['mix']
    if case=='A': st.update(last='fridge',at=mix+150*60000,log={'feed':mix+30*60000,'fridge':mix+150*60000},kept=False,feeds=[l['log']['feed'],mix+30*60000])
    else: st.update(last='feed',at=mix+30*60000,log={'feed':mix+30*60000},kept=True,feeds=[l['log']['feed'],mix+30*60000])
    for k in ('src','srcAt','own'): st.pop(k,None)
    s['projects']=[st,l]
    if planned:
        n=dict(l); n.update(id='l2',name='Next loaf',last=None,log={},at=0,startAt=nn-60000,when=1,created=ms(12,0)); n.pop('outcome',None); s['projects'].append(n)
    return s
def WOKE(wake=1,hrs=12.5):
    s=BAKED(30,'A'); st=s['projects'][0]; t=nn-int(hrs*H)
    st.update(last='feed',at=t,log={'feed':t},kept=False,wake=wake,feeds=st['feeds']+[t]); return s
def stp(*sels):
    def f(pg,b):
        pg.evaluate("location.hash='p-starter'");pg.clock.run_for(700)
        for x in sels:pg.locator(x).first.click();pg.clock.run_for(700)
        st=[x for x in b['data']['projects'] if x['id']=='starter'][0];return {k:st.get(k) for k in ('last','side','away','wake')}
    return f

S={
'H_gap':(BAKED(16),lambda pg,b:pg.evaluate("location.hash=''")),'st_gap':(BAKED(16),stp()),'st_gap30':(BAKED(30),stp()),'st_wake':(WOKE(1),stp()),
'H_stale':(BAKED(16,'B'),lambda pg,b:pg.evaluate("location.hash=''")),'st_stale':(BAKED(16,'B'),stp()),'st_side':(BAKED(16,'B'),stp('[data-where="side"]')),'st_infridge':(BAKED(16,'B'),stp('[data-where="fridge"]')),
'st_away':(BAKED(16),stp('#awayBtn')),'st_awayset':(BAKED(16),stp('#awayBtn','[data-away="2"]')),
'l_gap':(BAKED(16,'A',True),lambda pg,b:pg.evaluate("location.hash='p-l2'")),'l_gap30':(BAKED(30,'A',True),lambda pg,b:pg.evaluate("location.hash='p-l2'")),
'ask':(state(),None),'asked':(state(),seq('[data-nfix]')),'stay':(state(),seq('[data-nok]')),
'auto':(state(last=None,log={},tl=[dict(t=ms(18,0),v=25)]),seq('#done')),
'due':(due,None),
'autoundo':(state(last=None,log={},tl=[dict(t=ms(18,0),v=25)]),seq('#done','#tGo')),
'sheet':(state(nightOK=1),seq('#setBtn')),
's_out':(state(nightOK=1),seq('#setBtn','#rvOutR')),
's_temp':(state(nightOK=1),seq('#setBtn','#rvTempR')),
's_flav':(state(nightOK=1),seq('#setBtn','#rvFlavR')),
't_warm':(state(nightOK=1),seq('#setBtn','#rvTempR','[data-place="20"]')),
't_flav':(state(nightOK=1),seq('#setBtn','#rvFlavR','[data-f=cheese]')),
'o_set':(state(nightOK=1),seq('#setBtn','#rvOutR','#byGo')),
's_plan':(state(nightOK=1),seq('#setBtn','#rvPlanR')),
'early':(state(nightOK=1),seq('#earlier')),
'fold':(at('salt',5,nightOK=1),None),'d_f1':(at('salt',35,nightOK=1),None),'d_f2':(at('f1',35,nightOK=1),None),'d_f3':(at('f2',35,nightOK=1),None),'askfold':(at('salt',5),None),'askbulk':(at('f3',5),None),
'mixauto':(state(at=nn-12*H,log={'feed':nn-12*H},tl=[]),seq('#done')),
'proof':(at('shape',5),None),
'heat':(at('heat',20),None),'heat10':(at('heat',52),None),'cool':(at('cool',30),None),'fridge':(at('shape',5,route='fridge'),None),
'planned':(state(last=None,at=None,log={},tl=[],startAt=ms(7,0,27),target=ms(20,20,27),byT=ms(20,20,27)),None),
'frz':(at('f1',5,nightOK=1),seq('#setBtn','#rvTempR','[data-place="4"]')),
'frzout':(at('f1',5,nightOK=1),seq('#setBtn','#rvTempR','[data-place="4"]','#earlier')),
'starter':(state(),lambda pg,b:pg.evaluate("location.hash='p-starter'")),
'home':(state(),home),
'late':(state(last='cut',outcome={'r':'good'},log={}),lambda pg,b:(home(pg,b),pg.clock.run_for(500),pg.clock.fast_forward(50*60000),pg.clock.run_for(500),click('#bnGo')(pg,b),pg.clock.run_for(700),click('[data-when="0"]')(pg,b),pg.clock.run_for(600),click('#done')(pg,b))[-1]),
'wk3':(state(last=None,log={},when=1,tl=None),lambda pg,b:pg.evaluate("location.hash='p-starter'")),
'wk2':(state(last=None,log={},when=1,tl=None,startAt=ms(10,30,27)),lambda pg,b:pg.evaluate("location.hash='p-starter'")),
'h2':(state(last=None,log={},when=1,tl=None,startAt=ms(10,30,27)),home),
'e_row':(state(last=None,log={},tl=None),seq('[data-when="0"]','#setBtn')),
'e_plan':(state(),seq('#setBtn','#rvPlanR')),
'e_out':(state(),seq('#setBtn','#rvOutR')),
'e_day':(state(last='mix',log={'feed':ms(8,0),'mix':ms(18,30)},at=ms(18,30)),seq('#setBtn')),
'w_ask':(state(last=None,log={},tl=[dict(t=ms(18,0),v=25)]),None),'w_a':(state(last=None,log={},tl=[dict(t=ms(18,0),v=25)]),seq('[data-when="0"]')),
'w_b':(state(last=None,log={},tl=[dict(t=ms(18,0),v=25)]),seq('[data-when="1"]')),'w_x':(state(last=None,log={},tl=[dict(t=ms(18,0),v=25)]),seq('[data-when="x"]')),
'w_home':(state(last=None,log={},tl=[dict(t=ms(18,0),v=25)],when=1),home),
'st_feed':(WK(),lambda pg,b:(pg.evaluate("location.hash='p-starter'"),pg.clock.run_for(600),click('#earlier')(pg,b))[-1]),
'flow':(state(last='cut',outcome={'r':'good'},log={}),lambda pg,b:(home(pg,b),pg.clock.run_for(500),click('#bnGo')(pg,b),pg.clock.run_for(700),click('[data-when="0"]')(pg,b),pg.clock.run_for(600),click('#done')(pg,b),pg.clock.run_for(600),click('[data-put]')(pg,b))[-1]),

'S_busy':(state(nightOK=1),lambda pg,b:pg.evaluate("location.hash='p-starter'")),'S_left':(at('mix',3,nightOK=1),lambda pg,b:pg.evaluate("location.hash='p-starter'")),
'H_look':(state(at=nn-10*H,log={'feed':nn-10*H},tl=[],nightOK=1),home),

'H_new':(state(last=None,log={},tl=[dict(t=ms(18,0),v=25)]),home),'H_none':(state(last='cut',outcome={'r':'good'}),home),
'H_due':(due,home),'H_ask':(state(),home),'H_put':(state(cool={'v':18,'until':ms(7,30,27)},put=1,tl=[dict(t=ms(18,43),v=25),dict(t=ms(19,0),v=18),dict(t=ms(7,30,27),v=25)]),home),
'H_wait':(state(cool={'v':18,'until':ms(7,30,27)},put=0,tl=[dict(t=ms(18,43),v=25),dict(t=ms(19,0),v=18),dict(t=ms(7,30,27),v=25)]),home),
'H_fold':(at('salt',5,nightOK=1),home),'H_left':(at('mix',3,nightOK=1),home),'H_cool':(at('cool',30),home),'H_plan':(state(last=None,at=None,log={},tl=[],startAt=ms(7,0,27)),home),
'H_stdue':(STD(),home),'H_strise':(STR(),home),

'wk':(WK(),lambda pg,b:(pg.evaluate("location.hash='p-starter'"),pg.clock.run_for(600),pg.locator('#backAt').inner_text())[-1]),
'wk_skip':(WK(),lambda pg,b:(pg.evaluate("location.hash='p-starter'"),pg.clock.run_for(600),seq('#setBtn','#rvNextR')(pg,b) if 0 else [click(x)(pg,b) or pg.clock.run_for(500) for x in ('#setBtn','#rvNextR')],pg.locator('#nowH').inner_text())[-1]),

'legacy':(LEG(),lambda pg,b:(home(pg,b),pg.clock.run_for(500),pg.evaluate("s=>window.__ev(s)","JSON.stringify((({last,log,feeds})=>({last,log,n:feeds.length}))(starterP()))"))[-1]),
'trial3':(state(last='cut',outcome={'r':'good'}),lambda pg,b:(home(pg,b),pg.clock.run_for(500),[(click('.hbtn.red')(pg,b),pg.clock.run_for(700),click('#done')(pg,b),pg.clock.run_for(500),click('#setBtn')(pg,b),pg.clock.run_for(300),click('#delP')(pg,b),pg.clock.run_for(300),click('[data-fedq="0"]')(pg,b),pg.clock.run_for(700)) for _ in range(3)],[(x['last'],x['log'],x.get('feeds')) for x in b['data']['projects'] if x['type']=='starter'],sum(1 for x in b['data']['projects'] if x.get('unfed')))[-2:]),

'fresh':(FR(),None),'fresh_y':(FR(),seq('[data-fresh="1"]')),'fresh_n':(FR(),lambda pg,b:(seq('[data-fresh="0"]')(pg,b),[(x['last'],x['log'],x.get('feeds')) for x in b['data']['projects'] if x['id']=='starter'])[-1]),

'd_salt':(at('mix',200,nightOK=1),None),'d_shape':(at('pre',60,nightOK=1),None),'d_pre':(at('f3',600,nightOK=1),None),'d_bake':(at('heat',90,nightOK=1),None),'d_lid':(at('bake',40),None),'d_off':(at('lid',40),None),'d_cool':(at('off',20),None),'d_cut':(at('cool',200),None),

'h_new':(state(last=None,log={},tl=[dict(t=ms(18,0),v=25)]),home),
'h_plan':(state(last=None,at=None,log={},tl=[],startAt=ms(7,0,27)),home),
'h_none':(state(last='cut',outcome={'r':'good'}),home),

'ab_q':(state(last=None,log={},tl=[]),seq('#done','#setBtn','#delP')),
'ab_no':(state(last=None,log={},tl=[]),lambda pg,b:(seq('#done','#setBtn','#delP','[data-fedq="0"]')(pg,b),[(x['last'],x['log'],x.get('feeds')) for x in b['data']['projects'] if x['id']=='starter'])[-1]),
'ab_yes':(state(last=None,log={},tl=[]),lambda pg,b:(seq('#done','#setBtn','#delP','[data-fedq="1"]')(pg,b),[(x['last'],x['log'],x.get('feeds')) for x in b['data']['projects'] if x['id']=='starter'])[-1]),
'fed':(state(),lambda pg,b:(pg.evaluate("location.hash='p-starter'"),pg.clock.run_for(600),seq('#setBtn','#rvFedR')(pg,b))[-1]),
'fedset':(state(),lambda pg,b:(pg.evaluate("location.hash='p-starter'"),pg.clock.run_for(600),seq('#setBtn','#rvFedR')(pg,b),pg.fill('#stFed','2026-12-23T18:00'),seq('#stFedGo')(pg,b),[(x['last'],x['log'],x.get('feeds')) for x in b['data']['projects'] if x['id']=='starter'])[-1]),

'undosheet':(state(last=None,log={},tl=[dict(t=ms(18,0),v=25)]),seq('#done','[data-put]','#setBtn')),
'undo':(state(last=None,log={},tl=[dict(t=ms(18,0),v=25)]),seq('#done','#setBtn','#rvUndoR')),
'latr':(due,seq('#later')),

'put':(state(last=None,log={},tl=[dict(t=ms(18,0),v=25)]),seq('#done','[data-put]')),
'old':(state(cool={'v':19,'until':ms(7,45,27)},tl=[dict(t=ms(18,43),v=25),dict(t=ms(19,0),v=19),dict(t=ms(7,45,27),v=25)]),None),
'look':(state(at=nn-10*H,log={'feed':nn-10*H},tl=[],nightOK=1),None),
'looky':(state(at=nn-10*H,log={'feed':nn-10*H},tl=[],nightOK=1),seq('#earlier')),
'lookpre':(at('f3',5+70,nightOK=1),None),'lid':(at('lid',5),None),'lid2':(at('lid',24),None),'bake':(at('bake',5),None),
'cool60':(at('cool',60),None),'mixwait':(at('mix',5,nightOK=1),None),
'next':(at('salt',5,nightOK=1),seq('#setBtn','#rvNextR')),
'warm':(at('salt',5),seq('[data-nfix]')),

'n0':(state(last=None,log={},tl=[]),seq('#setBtn')),
'n_out':(state(last=None,log={},tl=[]),seq('#setBtn','#rvOutR')),
'n_set':(state(last=None,log={},tl=[]),seq('#setBtn','#rvOutR','#byGo')),
'n_mon':(state(last=None,log={},tl=[]),lambda pg,b:(seq('#setBtn','#rvOutR','[data-day="2"]')(pg,b),pg.fill('#byTime','10:00'),seq('#byGo')(pg,b))[-1]),
'n_early':(state(last=None,log={},tl=[]),lambda pg,b:(seq('#setBtn','#rvOutR')(pg,b),pg.fill('#byTime','09:00'),seq('#byGo')(pg,b))[-1]),
'n_kit':(state(last=None,log={},tl=[]),seq('#setBtn','#rvTempR')),
'n_loaf':(state(last=None,log={},tl=[]),seq('#setBtn','#rvLoavesR','[data-loaves="2"]')),
'n_who':(state(last=None,log={},tl=[]),seq('#setBtn','#rvWhoR','[data-who=sam]')),
'step2':(state(nightOK=1),seq('#setBtn','#rvStepR','#shB')),'step':(state(nightOK=1),seq('#setBtn','#rvStepR')),
'stset':(state(),lambda pg,b:(pg.evaluate("location.hash='p-starter'"),pg.clock.run_for(600),click('#setBtn')(pg,b))[-1]),
'stname':(state(),lambda pg,b:(pg.evaluate("location.hash='p-starter'"),pg.clock.run_for(600),seq('#setBtn','#rvNameR')(pg,b))[-1]),
'o_no':(state(nightOK=1),seq('#setBtn','#rvOutR','#byGo','#byUseE')),'sset':(at('f1',5),seq('#setBtn')),
}
S['cheer']=(state(),lambda pg,b:pg.evaluate("document.getElementById('yay').hidden=false"))
S['about']=(state(),lambda pg,b:pg.evaluate("document.querySelector('[data-about]').click()"))
n_=int(NOW.timestamp()*1000)
S['rate']=(at('cool',200),None)
S['done']=(at('cool',200,outcome={'r':'great'}),None)
S['shapedue']=(at('pre',30),None)
def h(sel,*more):
    def f(pg,b):
        pg.evaluate("location.hash=''");pg.clock.run_for(700)
        for s in (sel,)+more:
            pg.evaluate("s=>{const e=[...document.querySelectorAll(s)].find(e=>e.offsetParent);if(!e)throw s;e.click()}",s);pg.clock.run_for(600)
    return f
base=state(last='cut',outcome={'r':'good'})
S['x_recent']=(base,h('[data-duo=recent]'));S['x_comm']=(base,h('[data-duo=comm]'));S['x_kit']=(base,h('#kitBtn'))
S['x_past']=(base,lambda pg,b:pg.evaluate("location.hash='p-old1'"))
S['x_plan2']=(at('mix',5),seq('#setBtn','#rvPlanR'))
ASK={'w_ask','w_a','w_b','w_x','n_out','n_set','n_mon','n_early','e_row'}
for k,(st,fn) in S.items():
    for p in st['projects']:
        if p['type']=='loaf' and p.get('last') is None and k not in ASK:p.setdefault('when',1)
for k in ('sheet','autoundo','early','trial3','o_no','undo_x'):S.pop(k,None)
S['x_me']=(state(last='cut',outcome={'r':'good'}),h('#meBtn'))
def fresh(path):
    def f(pg,b):
        pg.add_init_script("localStorage.clear()");pg.evaluate("localStorage.clear()");pg.goto(B+path);pg.clock.run_for(2500);pg.wait_for_timeout(400)
    return f
S['x_welcome']=(state(),fresh('/'))
S['x_join']=(state(),fresh('/?k=testkitchen'))
_g=state();_g['projects']=[dict(id='l1',type='grow',name='Bubbles',created=ms(8,0,22),owner='baz',last='feed',at=ms(9,0,25),log={'feed':ms(9,0,25)},feeds=[ms(8,0,22),ms(9,0,23),ms(9,0,24),ms(9,0,25)],by={},temp=20,notes='',extra=0)]
S['x_grow']=(_g,None)
S['x_first']=(state(),lambda pg,b:(fresh('/')(pg,b),pg.locator('#sFork [data-v=new]').click())[-1])
S['x_code']=(state(),lambda pg,b:(fresh('/')(pg,b),pg.locator('#sFork [data-v=join]').click())[-1])
_g2=json.loads(json.dumps(_g));_g2['projects'][0].update(last=None,log={},feeds=[]);S['x_grow0']=(_g2,home)
_g3=json.loads(json.dumps(_g));_g3['projects'][0].update(last='d2',at=ms(9,0),log={'d1':ms(9,0,25),'d2':ms(9,0)},feeds=[ms(9,0,25),ms(9,0)])
S['x_growing']=(_g3,None);S['x_growinghome']=(_g3,home)

def grow(d,mins=0,due=False,rise=None):   # a starter part-way through its week: day d done, next feed due or not
    g=json.loads(json.dumps(_g));n=int(NOW.timestamp()*1000);t0=n-(24*H+5*60000 if due else 6*H)
    fs=[t0-(d-i)*24*H for i in range(1,d+1)]
    g['projects'][0].update(last='d%d'%d if d else None,at=fs[-1] if fs else ms(19,0),log={'d%d'%(i+1):f for i,f in enumerate(fs)},feeds=fs,created=fs[0] if fs else ms(19,0),rise=rise or {});return g
for d in range(0,8):
    if d:S['g_wait%d'%d]=(grow(d),None)
    S['g_do%d'%(d+1)]=(grow(d,due=True),None)
S['g_ready']=(grow(7,due=True,rise={'d6':'double','d7':'double'}),None)

def used(**k):   # just mixed: the scrapings are still in the jar
    s=at('mix',5,**k);l=[x for x in s['projects'] if x['id']=='l1'][0];st=s['projects'][0];st.update(last='feed',at=l['log']['feed'],log={'feed':l['log']['feed']},feeds=[l['log']['feed']]);return s
S['l_page']=(used(),None);S['l_home']=(used(),home);S['l_done']=(used(),seq('[data-left]'))
S['l_donehome']=(used(),lambda pg,b:(seq('[data-left]')(pg,b),home(pg,b))[-1])
S['l_starter']=(used(),lambda pg,b:(seq('[data-left]')(pg,b),pg.evaluate("location.hash='p-starter'"))[-1])
S['g_rise']=(grow(5,due=True),None);S['g_fed5']=(grow(4,due=True),seq('[data-rise=double]'))
S['g_sank']=(grow(7,due=True,rise={'d6':'double','d7':'double'}),seq('[data-float="0"]'));S['g_floats']=(grow(7,due=True,rise={'d6':'double','d7':'double'}),lambda pg,b:(seq('[data-float="1"]')(pg,b),home(pg,b))[-1])
# the leftover fed after mixing, 95 minutes on: back in the fridge until the next bake (pose #03, job done)
S['l_fridge']=(used(),lambda pg,b:(seq('[data-left]')(pg,b),pg.clock.fast_forward(95*60000),pg.clock.run_for(500),pg.evaluate("location.hash='p-starter'"),pg.clock.run_for(600))[-1])
# both overnight fridge waits (pose #25, out cold on the counter): the dough in the fridge overnight mid-bulk, and the shaped loaf proving in the fridge
def coldbulk():
    s=at('f3',30);l=[x for x in s['projects'] if x['id']=='l1'][0];t=l['log']['f3']+40*60000
    l.update(coldBulk=True,last='cbulk',at=t);l['log']['cbulk']=t;return s
S['n_coldbulk']=(coldbulk(),None)
S['n_fridgeproof']=(at('shape',60,route='fridge'),None)
S['n_fridgeproofhome']=(at('shape',60,route='fridge'),home)
# the bench rest (pose #31, the weekend paper): pre-shaped ten minutes ago, shaping not due yet
S['n_bench']=(at('pre',10),None)
S['n_benchhome']=(at('pre',10),home)
# the six approved stills set live (1 Jan): fold 1 not due yet, fold 2 not due yet, crisp the crust due, out to cool due, the cooling wait, cut due, a finished bake rated good
S['n_prefold']=(at('salt',10),None)
S['n_between']=(at('f1',10),None)
S['n_crisp']=(at('lid',31),None)
# the lid-off wait (pose #27, Barry Styles): lid off ten minutes ago, crisp the crust not due yet
S['n_lidwait']=(at('lid',10),None)
S['n_lidwaithome']=(at('lid',10),home)
S['n_outcool']=(at('off',11),None)
S['n_cooling']=(at('cool',30),None)
S['n_cutdue']=(at('cool',181),None)
S['n_eaten']=(state(last='cut',outcome={'r':'good'}),None)
