import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
WRAP="""(()=>{window.__c={};for(const n of ['lfMeasure','pinCut','ckPic','snapPut','mpMount','mpRecent','glassBook','fitChips','placeL2Map']){const f=window[n];if(typeof f!=='function')continue;window[n]=function(){const t=performance.now();try{return f.apply(this,arguments)}finally{const c=__c[n]||(__c[n]=[0,0]);c[0]++;c[1]+=performance.now()-t}}}})()"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,'');gfonts.use(pg);pg.set_viewport_size({'width':420,'height':912})
    cdp=ctx.new_cdp_session(pg)
    pg.goto(BASE+'#home');pg.wait_for_timeout(3500)
    pg.evaluate('window.__c={}')
    cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
    pg.evaluate("location.hash='#games'");pg.wait_for_timeout(9000)
    print('pinlog0',pg.evaluate('window.__pl'));pg.evaluate('window.__pl=[]');print('calls after open',pg.evaluate("Object.fromEntries(Object.entries(__c).map(([k,v])=>[k,[v[0],Math.round(v[1])]]))"))
    print('nodes',pg.evaluate("[document.querySelectorAll('*').length,document.querySelectorAll('#band *').length,document.querySelectorAll('#band svg *').length,document.querySelectorAll('.mprec svg *').length,document.querySelectorAll('.mprec .mpcard,.mprec .bkexc,.mprec a.bkexa').length]"))
    pg.wait_for_timeout(2000)
    # from Stats: open an item from the Stats tab
    pg.evaluate("[...document.querySelectorAll('#band .mptabs .pill')].find(b=>b.textContent.trim()==='Stats').click()");pg.wait_for_timeout(4000)
    pg.evaluate('window.__c={}')
    a=pg.evaluate_handle("[...document.querySelectorAll('#band a[href^=\\'#g-\\']')].find(a=>{const r=a.getBoundingClientRect();return r.top>150&&r.bottom<800&&r.height>10})").as_element()
    print('stats link',a and a.get_attribute('href'))
    bx=a.bounding_box();pg.touchscreen.tap(bx['x']+bx['width']/2,bx['y']+bx['height']/2);pg.wait_for_timeout(5000)
    print('calls tap from stats',pg.evaluate("Object.fromEntries(Object.entries(__c).map(([k,v])=>[k,[v[0],Math.round(v[1])]]))"),pg.evaluate('location.hash'))
    t=pg.evaluate("(()=>{const t=performance.now();document.body.style.setProperty('--zz',Math.random());app.style.paddingTop='0.1px';void document.body.offsetHeight;app.style.paddingTop='';void document.body.offsetHeight;return performance.now()-t})()")
    print('one forced relayout x2 (4x cpu) ms',round(t))
    b.close()
