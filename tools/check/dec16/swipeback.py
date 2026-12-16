# Dec 16: swipe back from an item page (board open, and docked): header and crumb are drawn during the swipe (no lfx layers while frozen),
# the board stays where it was, and a cancelled swipe brings the pull-up effect back
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
J="[(()=>{const j=document.querySelector('body>#app .joinrow');return j?Math.round(j.getBoundingClientRect().bottom):-1})(),document.querySelectorAll('body>#app .lfx').length,getComputedStyle(document.querySelector('body>#app .ghead')).opacity,Math.round(document.querySelector('body>#app .ghead').getBoundingClientRect().top),Math.round(document.querySelector('body>#app .book.gbk').getBoundingClientRect().top),Math.round(document.querySelector('body>#app .crumb').getBoundingClientRect().top)]"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for dock in [False,True]:
      for cancel in [False,True]:
        ctx,pg,errs=page(b,True,True,'');gfonts.use(pg);cdp=ctx.new_cdp_session(pg)
        T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
        pg.goto(BASE+'#home');pg.wait_for_timeout(1200);go(pg,'#games',2500);go(pg,'#g-snes-1887',2500)
        if dock:
            T('touchStart',[{'x':200,'y':650}])
            for i in range(1,17):T('touchMove',[{'x':200,'y':650-i*25}]);pg.wait_for_timeout(16)
            T('touchEnd',[]);pg.wait_for_timeout(1300)
        a=pg.evaluate(J)
        T('touchStart',[{'x':6,'y':420}])
        for i in range(1,(5 if cancel else 12)):T('touchMove',[{'x':6+i*14,'y':420}]);pg.wait_for_timeout(16)
        pg.wait_for_timeout(200);m=pg.evaluate(J);pg.screenshot(path=f'/tmp/ks/swb2_{"dock" if dock else "open"}_{"c" if cancel else "g"}.png')
        T('touchEnd',[]);pg.wait_for_timeout(1500);e=pg.evaluate("location.hash")
        r=pg.evaluate(J) if e=='#g-snes-1887' else None
        print('dock' if dock else 'open','cancel' if cancel else 'go','before',a,'mid',m,'after',e,r)
        if m[1]!=0:F+=1                       # no held layers while frozen
        if abs(m[4]-a[4])>3:F+=1
        if abs(m[0]-a[0])>3:F+=1              # join bar stays at the bottom              # board did not move
        if not dock and (m[2]!='1' or abs(m[3]-a[3])>3):F+=1
        if cancel and (e!='#g-snes-1887' or not r or r[1]==0):F+=1
        if not cancel and e!='#games':F+=1
        F+=len([x for x in errs if 'ERR_FAILED' not in x]);ctx.close()
    b.close()
print('FAILS',F)
