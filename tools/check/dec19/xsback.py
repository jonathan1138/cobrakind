# Dec 19 (JD's recording): on Retro games, Hardware, scroll the Explore row to Accessories and tap it; swipe back. The page under the
# swipe, and the page you land on, show the Explore row as a fresh page does: scrolled to its start, no link marked
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
Q="""(sel=>{const r=document.querySelector(sel);if(!r)return null;const q=r.querySelector('.brquick');if(!q)return 'no row';return {sl:Math.round(q.scrollLeft),marked:[...q.querySelectorAll('a')].filter(a=>a.className.trim()||a.matches(':focus')).map(a=>(a.querySelector('b')||a).textContent.trim()+'['+a.className+']')}})"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (True,False):
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg);cdp=ctx.new_cdp_session(pg)
        T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
        pg.goto(BASE+'#home');pg.wait_for_timeout(1200);go(pg,'#games',2500)
        pg.evaluate("(()=>{const b=[...document.querySelectorAll('#app button,#app a')].find(x=>x.textContent.trim()==='Hardware');if(b)b.click()})()");pg.wait_for_timeout(700)
        pg.evaluate("(()=>{const q=document.querySelector('#app .brquick');q.scrollLeft=q.scrollWidth})()");pg.wait_for_timeout(400)
        before=pg.evaluate(Q,'#app')
        a=pg.query_selector("#app .brquick a:last-child");a.tap();pg.wait_for_timeout(2600)
        print('on',pg.evaluate("location.hash"),pg.evaluate("document.querySelector('#app h1').textContent"),'row before tap',before)
        T('touchStart',[{'x':6,'y':420}])
        for i in range(1,8):T('touchMove',[{'x':6+i*14,'y':420}]);pg.wait_for_timeout(16)
        pg.wait_for_timeout(250);under=pg.evaluate(Q,'.ckunder')
        pg.screenshot(path=f"/tmp/ks/xsb_mid_{'L' if light else 'D'}.png")
        for i in range(8,14):T('touchMove',[{'x':6+i*14,'y':420}]);pg.wait_for_timeout(16)
        T('touchEnd',[])
        land0=None
        for _ in range(80):
            pg.wait_for_timeout(15)
            if pg.evaluate("location.hash==='#games'&&!!document.querySelector('#app h1')&&/Every retro/.test(document.querySelector('#app h1').textContent)"):land0=pg.evaluate(Q,'#app');break
        pg.wait_for_timeout(1500);land=pg.evaluate(Q,'#app')
        ok=isinstance(under,dict) and under['sl']==0 and not under['marked'] and land0 and land0['sl']==0 and land['sl']==0 and not land['marked']
        F+=0 if ok else 1
        print('light' if light else 'dark','under',under,'landed',land0,land,pg.evaluate("location.hash"),'OK' if ok else 'FAIL',[e for e in errs if 'ERR_FAILED' not in e][:2])
        ctx.close()
    b.close()
print('FAILS',F)
