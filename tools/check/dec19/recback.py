# Dec 19 (JD's recording): market Recent tab docked and scrolled, open a card, swipe back. The shelves under the swipe and on the
# page you land on must sit at the same place (no jump on landing)
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
POS="""(sel=>{const R=document.querySelector(sel);if(!R)return null;const t=[...R.querySelectorAll('.mprec .bkexmt>b')].find(e=>e.getBoundingClientRect().height>0&&e.getBoundingClientRect().top>60);return t?[t.textContent.trim().slice(0,18),Math.round(t.getBoundingClientRect().top)]:null})"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light,scroll in ((True,260),(False,520)):
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg);cdp=ctx.new_cdp_session(pg)
        T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
        pg.goto(BASE+'#home');pg.wait_for_timeout(1000);go(pg,'#games',3500)
        # dock the market card
        T('touchStart',[{'x':200,'y':700}])
        for i in range(1,22):T('touchMove',[{'x':200,'y':700-i*30}]);pg.wait_for_timeout(16)
        T('touchEnd',[]);pg.wait_for_timeout(1500)
        # scroll inside the docked panel
        T('touchStart',[{'x':200,'y':650}])
        for i in range(1,scroll//20+1):T('touchMove',[{'x':200,'y':650-i*20}]);pg.wait_for_timeout(16)
        T('touchEnd',[]);pg.wait_for_timeout(1800)
        before=pg.evaluate(POS,'#app')
        # open the first visible card in the Recent shelves
        href=pg.evaluate("(()=>{const a=[...document.querySelectorAll('#app .mprec a[href^=\"#\"], #app #band a[href^=\"#g-\"]')].find(a=>{const r=a.getBoundingClientRect();return r.height>40&&r.top>150&&r.top<600});if(!a)return null;a.click();return a.getAttribute('href')})()")
        pg.wait_for_timeout(2600)
        T('touchStart',[{'x':6,'y':420}])
        for i in range(1,8):T('touchMove',[{'x':6+i*14,'y':420}]);pg.wait_for_timeout(16)
        pg.wait_for_timeout(250);under=pg.evaluate(POS,'.ckunder')
        for i in range(8,15):T('touchMove',[{'x':6+i*14,'y':420}]);pg.wait_for_timeout(16)
        T('touchEnd',[])
        seq=[]
        for k in range(40):
            pg.wait_for_timeout(25)
            if pg.evaluate("location.hash")=='#games' and not pg.evaluate("!!document.querySelector('.ckunder')"):
                seq.append(pg.evaluate(POS,'#app'))
        seq=[s for s in seq if s]
        ys=[s[1] for s in seq]
        ok=bool(before and under and ys) and abs(under[1]-before[1])<=3 and all(abs(y-under[1])<=3 for y in ys)
        F+=0 if ok else 1
        print('light' if light else 'dark','scroll',scroll,'opened',href,'before',before,'under',under,'landed',sorted(set(ys))[:6],'OK' if ok else 'FAIL',[e for e in errs if 'ERR_FAILED' not in e][:2])
        ctx.close()
    b.close()
print('FAILS',F)
