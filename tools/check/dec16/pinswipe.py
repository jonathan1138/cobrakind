# Dec 16 (JD): swiping back from a market with its panel pulled up dropped the panel down mid-drag (the frozen window couldn't
# scroll as far as the page had). The panel must stay exactly where it was while you drag; phone, light + dark
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
P="(()=>{const p=document.querySelector('body>#app #band .hotb.mpb'),t=document.querySelector('body>#app .ptabs,body>#app #band .mptabs');return [Math.round(p.getBoundingClientRect().top),document.querySelector('body>#app').style.transform]})()"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg);cdp=ctx.new_cdp_session(pg)
        T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
        pg.goto(BASE+'#home');pg.wait_for_timeout(1500);go(pg,'#games',3000)
        pg.evaluate("document.querySelector('body>#app #band .hotb.mpb').scrollIntoView({block:'start'})");pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('body>#app #band .mppanel').scrollTop=300");pg.wait_for_timeout(400)
        a=pg.evaluate(P)
        T('touchStart',[{'x':8,'y':420}])
        for i in range(1,8):T('touchMove',[{'x':8+i*15,'y':420}]);pg.wait_for_timeout(20)
        pg.wait_for_timeout(150);m=pg.evaluate(P);pg.screenshot(path=f'/tmp/ks/pinsw_{light}.png')
        T('touchMove',[{'x':8,'y':420}]);T('touchEnd',[]);pg.wait_for_timeout(1200);z=pg.evaluate(P)
        print('light' if light else 'dark','before',a,'mid',m,'after cancel',z)
        if abs(a[0]-m[0])>1 or abs(a[0]-z[0])>1:F+=1
        F+=len([x for x in errs if 'ERR_FAILED' not in x]);ctx.close()
    b.close()
print('FAILS',F)
