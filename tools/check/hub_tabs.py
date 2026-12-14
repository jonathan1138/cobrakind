"""Front page market tabs on phones (JD, Dec 14): no tab cut in half at the left edge, the picked tab fully in view,
   arrows step a whole tab. python3 tools/check/hub_tabs.py [light]   (screenshots /tmp/ks/ht_*.png)"""
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv
CHK="""(()=>{const el=document.querySelector('.ptabs');const R=el.getBoundingClientRect();const A=[...el.children].map(a=>a.getBoundingClientRect());
 const cut=A.filter(r=>r.left<R.left-1&&r.right>R.left+1).length;const on=el.querySelector('a.on').getBoundingClientRect();
 return {cut,onIn:on.left>=R.left-1&&on.right<=R.right+1,first:(A.find(r=>r.right>R.left+1)||{}).left-R.left,sl:Math.round(el.scrollLeft)}})()"""
fails=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for W in (340,375,393,430):
        ctx,pg,errs=page(b,True,LT,"");pg.set_viewport_size({'width':W,'height':800})
        pg.goto(BASE+'#home');pg.wait_for_timeout(2500)
        tabs=pg.evaluate("[...document.querySelectorAll('.ptabs a')].map(a=>a.getAttribute('href'))")
        for h in tabs:
            go(pg,h,1500);r=pg.evaluate(CHK)
            bad=r['cut'] or not r['onIn'] or abs(r['first'])>1.5
            fails+=bad;print(W,h,r,'FAIL' if bad else 'ok')
            if h=='#m-items':pg.screenshot(path='/tmp/ks/ht_%d.png'%W,clip={'x':0,'y':0,'width':W,'height':700})
        # arrows
        go(pg,'#m-live',1500)
        for k in range(4):
            r_=pg.locator('.shb.r').first
            if r_.is_disabled():break
            r_.click();pg.wait_for_timeout(700);r=pg.evaluate(CHK);bad=r['cut'] or abs(r['first'])>1.5;fails+=bad;print(W,'arrow r',r,'FAIL' if bad else 'ok')
        pg.locator('.shb.l').first.click();pg.wait_for_timeout(700);r=pg.evaluate(CHK);bad=r['cut'] or abs(r['first'])>1.5;fails+=bad;print(W,'arrow l',r,'FAIL' if bad else 'ok')
        print([e for e in errs if 'ERR_FAILED' not in e][:2]);ctx.close()
print('FAILS',fails)
