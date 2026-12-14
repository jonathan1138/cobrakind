import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,'');cdp=ctx.new_cdp_session(pg)
    def drag(x,y0,y1,steps=16):
        cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y0}]})
        for i in range(1,steps+1):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y0+(y1-y0)*i/steps}]});pg.wait_for_timeout(16)
        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(1200)
    def swipe(y=420):
        cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':6,'y':y}]})
        for i in range(1,19):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':6+i*16,'y':y}]});pg.wait_for_timeout(12)
        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(1800)
    st=lambda:pg.evaluate("(()=>{const p=document.querySelector('#band .mppanel');const t=document.querySelector('[data-mpt].on,[data-mpt][aria-selected=true]');const v=document.querySelector('.mpvt .on, .mpvt [aria-selected=true]');return {h:location.hash,sy:Math.round(scrollY),tab:t&&t.dataset.mpt,sub:v&&v.textContent.trim(),inner:p?Math.round(p.scrollTop):null}})()")
    for mk,tab in [('funko','st'),('pinball','act'),('games','top')]:
        pg.goto(BASE+'#home');pg.wait_for_timeout(1500);go(pg,'#'+mk,2500)
        pg.locator(f'[data-mpt={tab}]').first.tap();pg.wait_for_timeout(1200)
        if tab=='st':
            pg.locator('.mpvt button, .mpvt a').nth(1).tap();pg.wait_for_timeout(900)
        drag(200,600,250);drag(200,600,250);drag(200,600,300)
        before=st()
        href=pg.evaluate("(()=>{const p=document.querySelector('#band .mppanel').getBoundingClientRect();const L=[...document.querySelectorAll('#band .mppanel a[href^=\"#\"]')].filter(a=>{const r=a.getBoundingClientRect();return r.height&&r.top>p.top+40&&r.bottom<Math.min(p.bottom,680)});const a=L[1]||L[0];a.setAttribute('data-tt','1');return a.getAttribute('href')})()")
        r=pg.evaluate("(()=>{const r=document.querySelector('[data-tt]').getBoundingClientRect();return [r.left+Math.min(r.width/2,60),r.top+r.height/2]})()")
        pg.touchscreen.tap(r[0],r[1]);pg.wait_for_timeout(2000)
        mid=pg.evaluate('location.hash')
        swipe();after=st()
        print(mk,tab,'\n  before',before,'\n  tapped',href,'->',mid,'\n  after ',after)
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
    b.close()
