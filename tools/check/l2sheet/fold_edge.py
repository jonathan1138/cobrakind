import sys;sys.path.insert(0,'.')
from harness import *
from playwright.sync_api import sync_playwright
js='js' in sys.argv
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,"try{localStorage.setItem('ck-lfjs','1')}catch(e){}" if js else '')
    pg.goto(BASE);pg.wait_for_timeout(1200);go(pg,'phone-apple-iphone',2500)
    cnt=lambda:pg.evaluate("[document.querySelectorAll('.lfx').length,document.querySelectorAll('.book>.lfsh').length,(document.querySelector('.ghead>.lfx')||{style:{}}).style.animationRange||'',(document.querySelector('.ghead>.lfx')||{style:{}}).style.transform||'']")
    print('start',cnt())
    # re-render: tap a condition pill
    pg.evaluate("[...document.querySelectorAll('#app button')].find(b=>b.textContent.trim()==='Fair').click()");pg.wait_for_timeout(600);print('after condition',cnt())
    pg.evaluate("window.scrollTo(0,240)");pg.wait_for_timeout(100);print('mid',cnt())
    # board sheet open/close via pull bar click
    pg.evaluate("window.scrollTo(0,0)");pg.wait_for_timeout(500)
    has=pg.evaluate("!!document.querySelector('.book .l2pull')")
    if has:
        pg.evaluate("document.querySelector('.book .l2pull').click()");pg.wait_for_timeout(700);print('sheet open',cnt(),pg.evaluate("!!document.querySelector('#l2m .book')"))
        pg.evaluate("document.querySelector('#l2m [data-close]').click()");pg.wait_for_timeout(700);print('sheet closed',cnt())
    # desktop width
    pg.set_viewport_size({'width':1200,'height':844});pg.wait_for_timeout(600);print('desktop',cnt())
    pg.set_viewport_size({'width':390,'height':844});pg.wait_for_timeout(600);print('phone again',cnt())
    # iOS toolbar-like height change shouldn't matter
    pg.set_viewport_size({'width':390,'height':760});pg.wait_for_timeout(600);print('shorter',cnt())
    pg.set_viewport_size({'width':390,'height':844});pg.wait_for_timeout(400)
    # perf: 4x CPU throttle, scripted scroll 0->S->0 one step per frame; frame intervals
    cdp=ctx.new_cdp_session(pg);cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
    r=pg.evaluate("""new Promise(res=>{const S=480,F=[];let i=0,last=performance.now();const N=120;
      const step=t=>{F.push(t-last);last=t;const k=i/N;window.scrollTo(0,Math.round(S*(k<.5?k*2:2-k*2)));i++;if(i<=N)requestAnimationFrame(step);else res(F)};requestAnimationFrame(step)})""")
    r=r[2:];r.sort();print('frames',len(r),'median %.1f p95 %.1f max %.1f ms'%(r[len(r)//2],r[int(len(r)*.95)],r[-1]))
    t=pg.evaluate("""(()=>{const t0=performance.now();for(let i=0;i<200;i++){window.scrollTo(0,(i*7)%480);window.dispatchEvent(new Event('scroll'))}return (performance.now()-t0)/200})()""")
    print('per scroll event (handler + scrollTo) %.3f ms at 4x'%t)
    print(errs);b.close()
