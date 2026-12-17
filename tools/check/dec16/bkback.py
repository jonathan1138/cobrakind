# Dec 16 (JD): on Baskets with the sheet pulled up and scrolled, open a basket and swipe back: same place (page, sheet list, card rows)
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
Q="(()=>{const s=document.querySelector('body>#app .pfh>.pfscroll'),r=document.querySelector('body>#app .bkexsc');return [scrollY,s?Math.round(s.scrollTop):null,r?Math.round(r.scrollLeft):null,location.hash]})()"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg);cdp=ctx.new_cdp_session(pg)
        T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
        pg.goto(BASE+'#home');pg.wait_for_timeout(1500);go(pg,'#baskets',3000)
        pg.evaluate("document.querySelector('body>#app .pfh').scrollIntoView({block:'start'})");pg.wait_for_timeout(900)
        pg.evaluate("const s=document.querySelector('body>#app .pfh>.pfscroll');s.scrollTop=Math.min(400,s.scrollHeight-s.clientHeight-10);const r=document.querySelector('body>#app .bkexsc');if(r)r.scrollLeft=120");pg.wait_for_timeout(700)
        a=pg.evaluate(Q)
        pg.evaluate("(()=>{const s=document.querySelector('body>#app .pfh>.pfscroll').getBoundingClientRect();const l=[...document.querySelectorAll('body>#app .pfh a[href^=\"#\"]')].find(x=>{const q=x.getBoundingClientRect();return q.top>s.top+20&&q.bottom<s.bottom-20&&q.left>=0&&q.right<=innerWidth});l.click()})()");pg.wait_for_timeout(2500)
        mid=pg.evaluate("location.hash")
        T('touchStart',[{'x':8,'y':420}])
        for i in range(1,14):T('touchMove',[{'x':8+i*24,'y':420}]);pg.wait_for_timeout(16)
        T('touchEnd',[]);pg.wait_for_timeout(2500);z=pg.evaluate(Q)
        print('light' if light else 'dark','before',a,'went to',mid,'after',z)
        if z[3]!='#baskets' or abs(z[0]-a[0])>2 or abs((z[1] or 0)-(a[1] or 0))>2 or abs((z[2] or 0)-(a[2] or 0))>2:F+=1
        F+=len([x for x in errs if 'ERR_FAILED' not in x]);ctx.close()
    b.close()
print('FAILS',F)
