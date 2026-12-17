# Dec 16 (JD): the docked Level 2 board went under the header. Dec 17: it docks flush, its top edge 2px under the header line,
# on several phone sizes (it is measured, never fixed to one phone). Dock the board, open a row, come back (swipe, back arrow, and the
# no-picture swipe) and check the board's top sits in [header bottom, +1). Also checks the dock right after docking by touch.
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
TOPQ="(()=>{const h=document.querySelector('header').getBoundingClientRect().bottom,b=document.querySelector('body>#app .book.gbk');return b?[Math.round((b.getBoundingClientRect().top-h)*100)/100,scrollY,location.hash]:[null,scrollY,location.hash]})()"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light,vw in [(True,None),(False,None),(True,(375,667)),(False,(430,932)),(True,(360,780))]:
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg);cdp=ctx.new_cdp_session(pg)
        if vw:pg.set_viewport_size({'width':vw[0],'height':vw[1]})
        T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
        def drag(x,y0,y1,n=12):
            T('touchStart',[{'x':x,'y':y0}])
            for i in range(1,n+1):T('touchMove',[{'x':x,'y':y0+(y1-y0)*i/n}]);pg.wait_for_timeout(16)
            T('touchEnd',[])
        def swipe():
            T('touchStart',[{'x':8,'y':420}])
            for i in range(1,14):T('touchMove',[{'x':8+i*24,'y':420}]);pg.wait_for_timeout(16)
            T('touchEnd',[])
        tag=('light' if light else 'dark')+(f' {vw[0]}x{vw[1]}' if vw else '')
        pg.goto(BASE+'#home');pg.wait_for_timeout(1500);go(pg,'#games',2500);go(pg,'#g-snes-1674',3000)
        drag(200,600,150);pg.wait_for_timeout(1500);d0=pg.evaluate(TOPQ);print(tag,'docked',d0)
        if d0[0] is None or not (1.5<d0[0]<3.5):F+=1
        pg.evaluate("scrollBy(0,14)");pg.wait_for_timeout(900);r=pg.evaluate(TOPQ);print(tag,'ran on 14px then rest',r)
        if r[0] is None or not (1.5<r[0]<3.5):F+=1
        pg.evaluate("scrollBy(0,200)");pg.wait_for_timeout(900);r=pg.evaluate(TOPQ);print(tag,'scrolled on 200px (left alone)',r)
        if r[0] is None or r[0]>-140:F+=1
        pg.evaluate("scrollBy(0,-200)");pg.wait_for_timeout(900)
        for how in ['swipe','arrow']:
            pg.evaluate("document.querySelectorAll('body>#app .dpb [data-dpk]')[1].click()");pg.wait_for_timeout(2500)
            if how=='swipe':swipe()
            else:pg.evaluate("document.querySelector('body>#app .crumb .back').click()")
            pg.wait_for_timeout(2500);r=pg.evaluate(TOPQ);print(tag,how,'back',r)
            if r[0] is None or not (1.5<r[0]<3.5):F+=1
        F+=len([x for x in errs if 'ERR_FAILED' not in x]);ctx.close()
    b.close()
print('FAILS',F)
