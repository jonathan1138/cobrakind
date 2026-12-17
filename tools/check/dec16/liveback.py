# Dec 16 evening (JD): swipe back with no picture of the page before (app opened on this page, or the phone reloaded it) must follow
# the finger and glide off at swipe pace, not jump. Also: let go early and the page stays. And the back slide (no picture) is slower.
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
REC="window.__R=[];const t0=performance.now();const f=()=>{const o=document.getElementById('cklive');__R.push([Math.round(performance.now()-t0),o?o.style.transform:null,location.hash]);if(performance.now()-t0<4000)requestAnimationFrame(f)};requestAnimationFrame(f)"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg);cdp=ctx.new_cdp_session(pg)
        T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
        tag='light' if light else 'dark'
        # 1. full swipe, slow drag
        pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3000);pg.evaluate(REC)
        T('touchStart',[{'x':8,'y':420}])
        for i in range(1,16):T('touchMove',[{'x':8+i*12,'y':420}]);pg.wait_for_timeout(30)
        mid=pg.evaluate("(()=>{const o=document.getElementById('cklive');return [o&&o.style.transform,location.hash]})()")
        T('touchEnd',[]);pg.wait_for_timeout(3000)
        R=pg.evaluate("__R");moving=[r for r in R if r[1]];xs=sorted(set(r[1] for r in moving))
        tr=[r[0] for r in moving];glide=(max(tr)-min(tr)) if tr else 0
        end=pg.evaluate("[location.hash,!!document.getElementById('cklive'),document.body.className,!!document.querySelector('.cklivesh')]")
        print(tag,'mid',mid,'steps',len(xs),'on screen ms',glide,'end',end)
        if not mid[0] or mid[1]=='#g-snes-1887' or len(xs)<10 or glide<500 or end[0]=='#g-snes-1887' or end[1] or end[3] or 'ckpushing' in end[2]:F+=1
        # 2. let go early: stays on the page
        pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3000)
        T('touchStart',[{'x':8,'y':420}])
        for i in range(1,5):T('touchMove',[{'x':8+i*12,'y':420}]);pg.wait_for_timeout(30)
        T('touchEnd',[]);pg.wait_for_timeout(3500)
        e2=pg.evaluate("[location.hash,!!document.getElementById('cklive'),document.body.className,!!document.querySelector('body>#app .ghead')]");print(tag,'cancel',e2)
        if e2[0]!='#g-snes-1887' or e2[1] or 'ckpushing' in e2[2] or not e2[3]:F+=1
        F+=len([x for x in errs if 'ERR_FAILED' not in x]);print(' errs',[x for x in errs if 'ERR_FAILED' not in x]);ctx.close()
    b.close()
print('FAILS',F)
