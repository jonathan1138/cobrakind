"""Bottom sheets (#intm, sheetDrag), real touches through CDP: drag the title row down frame by frame; a short drag springs
   back, a long one closes. python3 tools/check/sheet_drag.py"""
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,'');cdp=ctx.new_cdp_session(pg)
    T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
    SH="(()=>{const s=document.querySelector('#intm:not([hidden]) .sheet');return s?Math.round(s.getBoundingClientRect().top):null})()"
    def drag(y0,y1,steps=14,x=200,wait=700):
        T('touchStart',[{'x':x,'y':y0}]);fr=[]
        for i in range(1,steps+1):T('touchMove',[{'x':x,'y':y0+(y1-y0)*i/steps}]);pg.wait_for_timeout(16);fr.append(pg.evaluate(SH))
        T('touchEnd',[]);pg.wait_for_timeout(wait);return fr
    pg.goto(BASE+'#home');pg.wait_for_timeout(1200);go(pg,'#collections',2000)
    pg.evaluate("document.querySelector('[data-newwant]').click()");pg.wait_for_timeout(1000)
    t=pg.evaluate(SH);print('sheet top',t)
    fr=drag(t+20,t+90);print('short drag frames',fr,'-> back to',pg.evaluate(SH))
    fr=drag(t+20,t+420);print('long drag frames',fr[:6],'-> closed',pg.evaluate("document.querySelector('#intm').hidden"))
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
