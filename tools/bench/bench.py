import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
LT="""window.__lt=[];new PerformanceObserver(l=>{for(const e of l.getEntries())__lt.push([Math.round(e.startTime),Math.round(e.duration)])}).observe({type:'longtask',buffered:true});"""
def run(R,label,prof=False):
  with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,LT);gfonts.use(pg);pg.set_viewport_size({'width':420,'height':912})
    cdp=ctx.new_cdp_session(pg)
    pg.goto(BASE+'#home');pg.wait_for_timeout(3500)
    cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
    if prof:cdp.send('Profiler.enable');cdp.send('Profiler.setSamplingInterval',{'interval':200});cdp.send('Profiler.start')
    # 1) open the market (lands on Recent)
    pg.evaluate("__lt.length=0;window.__t0=performance.now();addEventListener('ck:routed',()=>{window.__tr=performance.now()},{once:true})")
    pg.evaluate("location.hash='#games'")
    pg.wait_for_function("window.__tr",timeout=20000)
    pg.wait_for_function("document.querySelector('#band .mprec .mprecm')",timeout=20000)
    t_rec=pg.evaluate("performance.now()-__t0");t_route=pg.evaluate("__tr-__t0")
    pg.wait_for_timeout(4000)
    lt1=pg.evaluate("__lt.slice()")
    # 2) tap Market on a Recent card
    if prof:
      p=cdp.send('Profiler.stop')['profile'];json.dump(p,open(f'/tmp/sh/prof_open.cpuprofile','w'))
    pg.evaluate("[...document.querySelectorAll('#band .mprec a,#band .mprec button')].find(a=>a.textContent.trim()==='Market').scrollIntoView({block:'center'})");pg.wait_for_timeout(1500)
    pg.evaluate("__lt.length=0")
    if prof:cdp.send('Profiler.start')
    bt=pg.evaluate_handle("[...document.querySelectorAll('#band .mprec a,#band .mprec button')].find(a=>a.textContent.trim()==='Market'&&a.getBoundingClientRect().top>150&&a.getBoundingClientRect().bottom<800)").as_element()
    box=bt.bounding_box()
    pg.evaluate("__lt.length=0;window.__tr=0;addEventListener('ck:routed',()=>{window.__tr=performance.now()},{once:true});window.__push=0;new MutationObserver((m,o)=>{if(document.getElementById('ckpushn')||document.getElementById('ckpushu')){window.__push=window.__push||performance.now()}}).observe(document.body,{childList:true});window.__t0=performance.now()")
    pg.touchscreen.tap(box['x']+box['width']/2,box['y']+box['height']/2)
    pg.wait_for_function("window.__tr",timeout=20000)
    t2=pg.evaluate("[__push?__push-__t0:null,__tr-__t0]")
    pg.wait_for_timeout(2500)
    lt2=pg.evaluate("__lt.slice()")
    if prof:
      p=cdp.send('Profiler.stop')['profile'];json.dump(p,open(f'/tmp/sh/prof_tap.cpuprofile','w'))
    print(label,'open market: routed %.0fms, recent shelves %.0fms'%(t_route,t_rec),'longtasks',lt1)
    print(label,'tap Market: slide starts %s ms, routed %.0f ms'%(t2[0] and round(t2[0]),t2[1]),'longtasks',lt2)
    b.close()
for R,l in [('/tmp/oldsite','old'),('/home/claude/cobrakind','new'),('/tmp/oldsite','old2'),('/home/claude/cobrakind','new2')]:
  import harness;harness.ROOT=R
  run(R,l,prof=(len(sys.argv)>1))
