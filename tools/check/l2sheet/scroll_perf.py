"""Scroll smoothness: frames and main-thread work while scrolling an item board (L2) and a market panel on a phone.
   python3 tools/check/l2sheet/scroll_perf.py [cpu-slowdown, default 4]"""
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
SLOW=float(sys.argv[1]) if len(sys.argv)>1 else 4
FR="""(()=>{window.__fr=[];window.__lt=[];let last=performance.now();const f=t=>{window.__fr.push(t-last);last=t;if(window.__frOn)requestAnimationFrame(f)};window.__frOn=1;requestAnimationFrame(f);
 try{new PerformanceObserver(l=>l.getEntries().forEach(e=>window.__lt.push(Math.round(e.duration)))).observe({type:'longtask',buffered:false})}catch(e){}})()"""
def stats(F):
    F=[x for x in F[2:]]
    if not F:return 'no frames'
    F.sort();n=len(F);slow=sum(1 for x in F if x>20);vslow=sum(1 for x in F if x>34)
    return f'frames {n}, median {F[n//2]:.1f}ms, p95 {F[int(n*.95)]:.1f}ms, max {F[-1]:.0f}ms, >20ms {slow}, >34ms {vslow}'
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,'');cdp=ctx.new_cdp_session(pg)
    cdp.send('Emulation.setCPUThrottlingRate',{'rate':SLOW})
    def gesture(x,y,dy,speed=900,reps=1):
        cdp.send('Input.synthesizeScrollGesture',{'x':x,'y':y,'yDistance':dy,'speed':speed,'gestureSourceType':'touch','repeatCount':reps,'repeatDelayMs':120})
    def run(name,setup,moves):
        setup();pg.wait_for_timeout(600)
        cdp.send('Tracing.start',{'categories':'devtools.timeline,disabled-by-default-devtools.timeline','transferMode':'ReturnAsStream'})
        pg.evaluate(FR)
        for m in moves:gesture(*m)
        pg.wait_for_timeout(500);pg.evaluate('window.__frOn=0')
        done={}
        cdp.on('Tracing.tracingComplete',lambda e:done.update(e))
        cdp.send('Tracing.end')
        for _ in range(100):
            if done:break
            pg.wait_for_timeout(100)
        data=b''
        while True:
            r=cdp.send('IO.read',{'handle':done['stream']});data+=r['data'].encode() if not r.get('base64Encoded') else __import__('base64').b64decode(r['data'])
            if r.get('eof'):break
        cdp.send('IO.close',{'handle':done['stream']})
        ev=json.loads(data)['traceEvents'] if data.strip().startswith(b'{') else json.loads(data)
        agg={}
        for e in ev:
            if e.get('ph')=='X' and e.get('name') in ('Layout','UpdateLayoutTree','Paint','EventDispatch','FunctionCall','TimerFire','FireAnimationFrame','HitTest','PrePaint','Layerize','RunTask'):
                k=e['name']
                if k=='EventDispatch':k+=':'+e.get('args',{}).get('data',{}).get('type','?')
                a=agg.setdefault(k,[0,0.0,0.0]);a[0]+=1;d=e.get('dur',0)/1000;a[1]+=d;a[2]=max(a[2],d)
        F=pg.evaluate('window.__fr');LT=pg.evaluate('window.__lt')
        print(f'== {name}: {stats(F)}; long tasks {LT[:8]}')
        for k,(n,t,mx) in sorted(agg.items(),key=lambda x:-x[1][1])[:12]:print(f'   {k:32s} n={n:4d} total={t:7.1f}ms max={mx:6.1f}ms')
    def dock(h):
        pg.goto(BASE+'#home');pg.wait_for_timeout(1200);go(pg,h,3000)
    run('market panel (#games, docked, scroll list)',lambda:(dock('#games'),gesture(200,600,-500),pg.wait_for_timeout(800)),[(200,650,-700,1200),(200,300,700,1200),(200,650,-900,1800)])
    run('item board L2 (#g-snes-1674)',lambda:(dock('#g-snes-1674')),[(200,650,-500,900),(200,650,-800,1500),(200,300,800,1500)])
    run('pinball market panel',lambda:(dock('#pinball'),gesture(200,600,-500),pg.wait_for_timeout(800)),[(200,650,-900,1500),(200,300,900,1500)])
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
