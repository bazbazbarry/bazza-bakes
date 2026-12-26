"""Serves the app, freezes the clock at Sat 26 Dec 2026 19:17, fakes the API, and opens a page in any state."""
import sys,json,datetime as dt
from playwright.sync_api import sync_playwright
import http.server,threading,functools,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'check','out');os.makedirs(OUT,exist_ok=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=ROOT));threading.Thread(target=srv.serve_forever,daemon=True).start()
B=f'http://127.0.0.1:{srv.server_port}'
ERR={}
NOW=dt.datetime(2026,12,26,19,17,tzinfo=dt.timezone.utc)
def ms(h,m,d=26):return int(dt.datetime(2026,12,d,h,m,tzinfo=dt.timezone.utc).timestamp()*1000)
def past(k,mix,W=640,T=20):  # earlier loaf giving peakW
    f=ms(8,0,20-k);return dict(id=f'old{k}',type='loaf',name='x',created=f,owner='baz',last='cut',at=f+9e7,log={'feed':f,'mix':f+W*60000},by={},temp=20,route='same',bakeAt='08:00',loaves=1,notes='',extra=0,outcome={'r':'good'})
def state(**kw):
    p=dict(id='l1',type='loaf',name='Saturday loaf',created=ms(18,40),owner='baz',last='feed',at=ms(18,43),log={'feed':ms(18,43)},by={'feed':'baz'},temp=20,route='same',bakeAt='08:00',loaves=1,notes='',extra=0,tl=[dict(t=ms(18,43),v=25)]);p.update(kw)
    return dict(kitchen={'name':"Baz's kitchen",'lvl':'some'},people={'baz':{'name':'Baz'},'sam':{'name':'Sam'}},projects=[dict(id='starter',type='starter',name='Bubbles',created=ms(8,0,1),owner='baz',last='fridge',at=ms(9,0,22),log={'feed':ms(8,0,22)},by={},temp=20,notes='',extra=0),past(1,0),past(2,0),p])
def run(jobs,size=None):
    size=size or (int(os.environ.get("W","430")),int(os.environ.get("HH","932")))
    with sync_playwright() as pw:
        b=pw.chromium.launch();out=[]
        for name,st,now,fn in jobs:
            c=b.new_context(viewport=dict(width=size[0],height=size[1]),device_scale_factor=2,timezone_id='Europe/London',locale='en-GB',reduced_motion='reduce',service_workers='block')
            pg=c.new_page();errs=[];pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("console",lambda m:errs.append(m.text) if m.type=="error" and "ERR_" not in m.text else None)
            box={'ver':1,'data':st}
            def api(r):
                if '/api/state' in r.request.url:
                    if r.request.method=='PUT':
                        box['data']=json.loads(r.request.post_data)['data'];box['ver']+=1;r.fulfill(json={'ver':box['ver']})
                    else:r.fulfill(json=box)
                else:r.fulfill(status=200,json={})
            pg.route('**/api/**',api)
            def html(r):
                t=open(ROOT+'/index.html').read();m='const byId=id=>D.projects.find(p=>p.id===id);';assert m in t;t=t.replace(m,m+'window.__ev=s=>eval(s);',1);r.fulfill(body=t,content_type='text/html')
            pg.route(lambda u:u.split('#')[0].split('?')[0].endswith('/'),html)
            pg.route('**fonts.googleapis**',lambda r:r.abort())
            pg.add_init_script("localStorage.setItem('bazza-me-testkitchen','baz');localStorage.setItem('bazza-kid','testkitchen');localStorage.setItem('bazza-k-testkitchen',%s)"%json.dumps(json.dumps(st)))
            pg.clock.install(time=now);
            pg.goto(B+'/?k=testkitchen#p-l1');pg.clock.run_for(2500);pg.wait_for_timeout(500)
            r=fn(pg,box) if fn else None
            pg.clock.run_for(800);pg.wait_for_timeout(250)
            pg.screenshot(path=f'{OUT}/{name}.png',full_page=True);ERR[name]=errs;c.close()
        b.close()
