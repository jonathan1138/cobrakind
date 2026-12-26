# Every kind of page, on a slow phone (4x slower CPU than this machine): how long from the tap until the page is drawn, the longest freeze,
# how much is on the page, what keeps running when it sits still, and how it scrolls. Pages are found by following links, one or two of each kind.
# Usage: pages.py OUT.json [route route ...]   Limits: drawn 1000 ms (first visit) / 500 (again), freeze 200 ms, still 5% busy, slow scroll frames 5%
import sys,json,re,time,io
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
from PIL import Image
o=io.BytesIO();Image.new('RGB',(180,240),(120,130,150)).save(o,'JPEG');JPG=o.getvalue()
OUT=sys.argv[1];ONLY=sys.argv[2:]
src=open('/home/claude/cobrakind/index.html').read();r0=src.index('async function route()');rt=src[r0:src.index('\nfunction ',r0+100)]
SEED=ONLY or list(dict.fromkeys(['home']+re.findall(r"h==='([a-z0-9-]+)'",rt)))
SKIP=re.compile(r'^(start|welcome$)')
LT="window.__lt=[];new PerformanceObserver(l=>{for(const e of l.getEntries())__lt.push([e.startTime,e.duration])}).observe({type:'longtask',buffered:true});"
GO="""h=>new Promise(done=>{__lt.length=0;const t=performance.now();let d=0;const fin=()=>{if(d)return;d=1;const r=performance.now()-t;requestAnimationFrame(()=>requestAnimationFrame(()=>done([r,performance.now()-t,t])))};
 addEventListener('ck:routed',fin,{once:true});setTimeout(fin,15000);location.hash=h})"""
SC="""()=>new Promise(done=>{const F=[];let y=scrollY,l=performance.now(),n=0;const mx=document.documentElement.scrollHeight-innerHeight;if(mx<200)return done([0,0,0]);const f=t=>{const now=performance.now();F.push(now-l);l=now;y+=45;scrollTo(0,y);if(++n<70&&y<mx)requestAnimationFrame(f);else done([F.length,F.filter(x=>x>50).length,Math.round(Math.max(...F))])};requestAnimationFrame(f)})"""
ST="""()=>({nodes:document.getElementsByTagName('*').length,app:document.querySelectorAll('#app *').length,anim:document.getAnimations().filter(a=>{const e=a.effect,i=e&&e.getTiming().iterations,t=e&&e.target;return i===Infinity&&a.playState==='running'&&t}).map(a=>(a.animationName||'?')).reduce((m,k)=>(m[k]=(m[k]||0)+1,m),{}),h:document.documentElement.scrollHeight,links:[...new Set([...document.querySelectorAll('#app a[href^="#"]')].map(a=>a.getAttribute('href').slice(1)))].slice(0,400),nf:/not found|doesn.t exist/i.test((document.querySelector('#app h1')||{}).textContent||'')})"""
def pat(h):
    h=re.sub(r'\d+','N',h)
    for p in('g','hw','p','post','car','phone','arc','hh','pkmn','mtgc','pkse','mtse','cn','bu','fr','mfr','maker','pmk','cat','c','u','ot','lgs','lgf','by','in','fx','basket','coll','agg','cy','lgt','coinser'):
        if re.match(p+'-',h):
            m=re.search(r'-(reviews|ratings|market|lots|hw|about|mod|stats)$',h);return p+'-*'+(m[0] if m else '')
    return re.sub(r'(-[a-zN0-9_.=%]+){2,}$','-*',h)
def met(c):return {m['name']:m['value'] for m in c.send('Performance.getMetrics')['metrics']}
R={};seen={};Q=list(SEED)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--js-flags=--expose-gc'])
    def fresh():
        ctx,pg,errs=page(br,True,True,INIT+LT);ctx.route(re.compile(r'https://'),lambda r:r.fulfill(status=200,content_type='image/jpeg',body=JPG) if re.search(r'webp|jpg|png|jpeg',r.request.url) else r.abort())
        pg.set_viewport_size({'width':420,'height':844});c=ctx.new_cdp_session(pg);c.send('Performance.enable');c.send('Emulation.setCPUThrottlingRate',{'rate':4});t=time.time();pg.goto(BASE+'#home');pg.wait_for_timeout(4500);return ctx,pg,errs,c
    ctx,pg,errs,c=fresh();R['(open the app)']={'load':pg.evaluate("(()=>{const n=performance.getEntriesByType('navigation')[0],p=performance.getEntriesByName('first-contentful-paint')[0];return [Math.round(p?p.startTime:0),Math.round(n.domContentLoadedEventEnd)]})()"),'freeze':round(max([x[1] for x in pg.evaluate('__lt')]+[0]))}
    k=0
    while Q:
        h=Q.pop(0);p=h if h in SEED else pat(h)
        if SKIP.match(h) or seen.get(p,0)>=(1 if h in SEED else 1) or h in R:continue
        seen[p]=seen.get(p,0)+1;k+=1
        if k%45==0:ctx.close();ctx,pg,errs,c=fresh()
        try:
            ne=len(errs);a=pg.evaluate(GO,h);pg.wait_for_timeout(2300);lt=[x for x in pg.evaluate('__lt') if x[0]>=a[2]-5];s=pg.evaluate(ST)
            m0=met(c);pg.wait_for_timeout(1200);m1=met(c);sc=pg.evaluate(SC);pg.evaluate(GO,'home' if h!='home' else 'search');pg.wait_for_timeout(900);b=pg.evaluate(GO,h);pg.wait_for_timeout(500);lb=[x for x in pg.evaluate('__lt') if x[0]>=b[2]-5]
            R[h]={'first':round(a[1]),'again':round(b[1]),'freeze':round(max([x[1] for x in lt]+[0])),'freeze2':round(max([x[1] for x in lb]+[0])),'busy':round((m1['TaskDuration']-m0['TaskDuration'])/1.2*100/4,1),'nodes':s['app'],'anim':s['anim'],'scroll':sc,'h':s['h'],'nf':s['nf'],'err':[e[:160] for e in errs[ne:] if 'ERR_' not in e]}
            if not ONLY:Q+= [l for l in s['links'] if pat(l) not in seen]
        except Exception as e:R[h]={'fail':str(e)[:200]};ctx.close();ctx,pg,errs,c=fresh()
        json.dump(R,open(OUT,'w'),indent=0)
print('DONE',len(R))
