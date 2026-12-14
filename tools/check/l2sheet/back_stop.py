import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,'');cdp=ctx.new_cdp_session(pg)
    T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
    def drag(x,y0,y1,steps=16):
        T('touchStart',[{'x':x,'y':y0}])
        for i in range(1,steps+1):T('touchMove',[{'x':x,'y':y0+(y1-y0)*i/steps}]);pg.wait_for_timeout(16)
        T('touchEnd',[]);pg.wait_for_timeout(1200)
    def swipe():
        T('touchStart',[{'x':6,'y':420}])
        for i in range(1,19):T('touchMove',[{'x':6+i*16,'y':420}]);pg.wait_for_timeout(12)
        T('touchEnd',[]);pg.wait_for_timeout(1800)
    def tapq(js,siv=True):
        r=pg.evaluate("(()=>{const a="+js+";if(!a)return null;"+("a.scrollIntoView({block:'center'});" if siv else "")+"const q=a.getBoundingClientRect();return [q.left+Math.min(q.width/2,40),q.top+q.height/2]})()")
        pg.touchscreen.tap(r[0],r[1]);pg.wait_for_timeout(1500)
    S="(()=>{const p=document.querySelector('#band .mppanel'),t=document.querySelector('[data-mpt][aria-selected=true]'),v=document.querySelector('.mpvt [aria-selected=true]'),m=document.getElementById('intm');return [location.hash,Math.round(scrollY),t&&t.dataset.mpt,v&&v.textContent,p&&Math.round(p.scrollTop),m&&!m.hidden?(m.querySelector('h2,h3')||{}).textContent:'no sheet']})()"
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    tapq("document.querySelector('a[href=\"#games\"]')") if pg.evaluate("!!document.querySelector('a[href=\"#games\"]')") else go(pg,'#games',2500)
    pg.wait_for_timeout(1500);print('1 market',pg.evaluate(S))
    drag(200,600,300);print('2 docked',pg.evaluate(S))
    tapq("document.querySelector('[data-mpst=sell]')");print('3 sheet',pg.evaluate(S))
    tapq("[...document.querySelectorAll('#intm button,#intm a')].find(b=>/most for sale/i.test(b.textContent))");print('4 jumped',pg.evaluate(S))
    tapq("(()=>{const p=document.querySelector('#band .mppanel').getBoundingClientRect();return [...document.querySelectorAll('#band .mppanel a[href^=\"#\"]')].find(a=>{const r=a.getBoundingClientRect();return r.height&&r.top>p.top+60&&r.bottom<600})})()",False);print('5 item',pg.evaluate(S))
    swipe();print('6 back',pg.evaluate(S))
    swipe();print('7 back',pg.evaluate(S))
    pg.wait_for_timeout(500);print('7b',pg.evaluate(S))
    pg.evaluate("document.getElementById('intm').hidden=true");pg.wait_for_timeout(300)
    swipe();print('8 back',pg.evaluate(S))
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
