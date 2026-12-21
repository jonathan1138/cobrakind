# Dec 20 night (JD video: "the flash" on every back swipe = the page stands still for several frames, then jumps ~120-180px and the
# page underneath pops in). Measures, at 4x CPU on a phone: from the finger's first touch at the edge to the first frame where the page
# has moved, the longest frame gap in the first 300ms, and long tasks. Usage: swipestart.py [market] [item]  env CPU=4
import sys,os,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
from playwright.sync_api import sync_playwright
MK=sys.argv[1] if len(sys.argv)>1 else '#games';IT=sys.argv[2] if len(sys.argv)>2 else '#g-snes-1887';CPU=float(os.environ.get('CPU','4'))
IMG="Object.defineProperty(window,'CK_IMG',{value:{base:'http://ck.test/testimg'},writable:false,configurable:false});try{localStorage.removeItem('ck-imgp')}catch(e){}"
MEAS=r"""window.__sw={t0:0,moved:0,frames:[],lt:[]};
addEventListener('touchstart',e=>{if(e.touches[0].clientX<44){__sw.t0=performance.now();__sw.moved=0;__sw.frames=[];__sw.xs=[];const f=t=>{__sw.frames.push(t);const m=/translate3d\((-?[\d.]+)px/.exec(document.getElementById('app').style.transform||'');(__sw.xs=__sw.xs||[]).push(m?+m[1]:0);if(t-__sw.t0<700)requestAnimationFrame(f)};requestAnimationFrame(f)}},{capture:true,passive:true});
try{new PerformanceObserver(l=>l.getEntries().forEach(e=>__sw.lt.push([Math.round(e.startTime),Math.round(e.duration)]))).observe({type:'longtask',buffered:false})}catch(e){}
addEventListener('DOMContentLoaded',()=>{const a=document.getElementById('app');new MutationObserver(()=>{if(__sw.t0&&!__sw.moved&&/translate3d\((?!0px)/.test(a.style.transform))__sw.moved=performance.now()}).observe(a,{attributes:true,attributeFilter:['style']})});"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,IMG+MEAS);cdp=ctx.new_cdp_session(pg)
    T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
    pg.goto(BASE+'#home');pg.wait_for_timeout(1200);go(pg,MK,3000);pg.evaluate("scrollTo(0,0)");pg.wait_for_timeout(500)
    # open the item the way a finger does: tap its card if there is one, else go there
    go(pg,IT,3000)
    cdp.send('Emulation.setCPUThrottlingRate',{'rate':CPU});pg.wait_for_timeout(1500)
    res=[]
    for run in range(1):
        T('touchStart',[{'x':6,'y':420}])
        for i in range(1,22):T('touchMove',[{'x':6+i*12,'y':420}]);pg.wait_for_timeout(16)
        T('touchEnd',[]);pg.wait_for_timeout(2500)
        s=pg.evaluate("__sw")
        fr=s['frames'];gaps=[round(fr[i]-fr[i-1]) for i in range(1,len(fr)) if fr[i]-s['t0']<400]
        first=round(s['moved']-s['t0']) if s['moved'] else None
        lt=[x for x in s['lt'] if x[0]>=s['t0']-5 and x[0]<s['t0']+600]
        xs=s.get('xs',[]);jumps=[round(xs[i]-xs[i-1]) for i in range(1,len(xs))]
        print('page x per frame',[round(x) for x in xs[:24]]);print('biggest one-frame jump',max(jumps) if jumps else None,'px')
        print('first move after',first,'ms; worst frame gap',max(gaps) if gaps else None,'ms; gaps',gaps[:14],'; long tasks',[(x[0]-round(s['t0']),x[1]) for x in lt],'; now at',pg.evaluate("location.hash"))
    cdp.send('Emulation.setCPUThrottlingRate',{'rate':1})
    print('errs',[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close();b.close()
