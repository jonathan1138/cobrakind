# Dec 16 evening (JD has Reduce Motion on): page movement ignores it. A tap on a market and on an item slides in; a swipe back glides
# (not a 1ms jump); the back slide plays. Also: every basket flip control's preview side is grey.
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
OBS="window.__S=[];new MutationObserver(()=>{__S.push([...document.querySelectorAll('.ckpushl')].map(x=>x.id).join(','))}).observe(document.body,{childList:true})"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg);pg.emulate_media(reduced_motion='reduce');cdp=ctx.new_cdp_session(pg)
        T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
        pg.goto(BASE+'#home');pg.wait_for_timeout(2500)
        print('reduce?',pg.evaluate("matchMedia('(prefers-reduced-motion: reduce)').matches"))
        def tap(sel):
            r=pg.evaluate("s=>{const a=document.querySelector(s);a.scrollIntoView({block:'center'});const q=a.getBoundingClientRect();return [q.x+q.width/2,q.y+q.height/2]}",sel);pg.wait_for_timeout(400)
            pg.evaluate(OBS);T('touchStart',[{'x':r[0],'y':r[1]}]);pg.wait_for_timeout(60);T('touchEnd',[]);pg.wait_for_timeout(2500)
            S=set(pg.evaluate("__S"));print(sel,pg.evaluate("location.hash"),sorted(S));return 'ckpushn' in ''.join(S)
        if not tap('body>#app a.cat.go[href="#games"]'):F+=1
        if not tap('body>#app #band a[href^="#g-"]'):F+=1
        # swipe back: on screen for a real glide
        pg.evaluate("window.__G=[];const t0=performance.now();const f=()=>{__G.push([Math.round(performance.now()-t0),!!document.querySelector('.ckunder,#cklive')]);if(performance.now()-t0<3000)requestAnimationFrame(f)};requestAnimationFrame(f)")
        T('touchStart',[{'x':8,'y':420}])
        for i in range(1,12):T('touchMove',[{'x':8+i*14,'y':420}]);pg.wait_for_timeout(16)
        t_rel=pg.evaluate("performance.now()");T('touchEnd',[]);pg.wait_for_timeout(3200)
        G=pg.evaluate("__G");on=[g[0] for g in G if g[1]];span=(max(on)-min(on)) if on else 0
        print(' swipe back on screen',span,'ms ->',pg.evaluate("location.hash"))
        if span<250 or pg.evaluate("location.hash")!='#games':F+=1
        # grey preview side on a browsed basket
        go(pg,'#basket-l4',3000)
        g=pg.evaluate("[...document.querySelectorAll('body>#app .bxsvw')].map(e=>getComputedStyle(e).backgroundColor)");print(' preview bg',g)
        if not g or any(x in ('rgba(0, 0, 0, 0)','transparent') for x in g):F+=1
        F+=len([x for x in errs if 'ERR_FAILED' not in x]);ctx.close()
    b.close()
print('FAILS',F)
