"""Docked panel: a pull down with the list at its top pulls the panel back down (JD, Dec 12); with the list scrolled, it scrolls the list."""
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,'');cdp=ctx.new_cdp_session(pg)
    T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
    def drag(y0,y1,steps=16,x=200,wait=1200):
        T('touchStart',[{'x':x,'y':y0}])
        for i in range(1,steps+1):T('touchMove',[{'x':x,'y':y0+(y1-y0)*i/steps}]);pg.wait_for_timeout(16)
        T('touchEnd',[]);pg.wait_for_timeout(wait)
    S="(()=>{const e=document.elementFromPoint(200,450);let p=e;while(p&&p!==document.body&&!(p.scrollHeight>p.clientHeight+1&&/auto|scroll/.test(getComputedStyle(p).overflowY)))p=p.parentElement;return [Math.round(scrollY),p&&p!==document.body?Math.round(p.scrollTop):null]})()"
    TOP="(()=>{const e=document.elementFromPoint(200,450);let p=e;while(p&&p!==document.body&&!(p.scrollHeight>p.clientHeight+1&&/auto|scroll/.test(getComputedStyle(p).overflowY)))p=p.parentElement;if(p&&p!==document.body)p.scrollTop=0})()"
    pg.goto(BASE+'#home');pg.wait_for_timeout(1200)
    for h in ['#games','#g-snes-1674']:
        go(pg,h,2500);drag(600,250);drag(600,250)
        a=pg.evaluate(S);drag(600,350);b1=pg.evaluate(S)          # scroll the list down
        drag(350,600);c=pg.evaluate(S)                            # list back up (not the panel)
        pg.evaluate(TOP);pg.wait_for_timeout(300)                  # the list reaches its top
        drag(350,600,wait=1500);d=pg.evaluate(S)                  # now the panel comes down
        drag(600,250);drag(600,250);pg.evaluate("(()=>{const p=document.querySelector('#band .mppanel');if(p)p.scrollTop=0})()");pg.evaluate(TOP);pg.wait_for_timeout(300);e1=pg.evaluate(S)  # dock again, list at top
        pg.wait_for_timeout(500);drag(350,372,steps=14,wait=1500);f=pg.evaluate(S)          # a small pull springs back
        print(h,'docked',a,'list down',b1,'list up',c,'pulled',d,'redocked',e1,'small pull',f)
    print([x for x in errs if 'ERR_FAILED' not in x][:3])
