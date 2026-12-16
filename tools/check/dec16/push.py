# Dec 16: page push — main page -> market, and Level 2 row -> post, slide in (View Transitions). Mid-way frames, both themes.
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg)
        cdp=ctx.new_cdp_session(pg);cdp.send('Animation.enable')
        tag='l' if light else 'd'
        pg.goto(BASE+'#home');pg.wait_for_timeout(3000)
        print(tag,'vt',pg.evaluate("!!document.startViewTransition"))
        href=pg.evaluate("(()=>{const a=[...document.querySelectorAll('#app a[href^=\"#\"]')].find(a=>a.offsetParent&&/^#(m-|games|modern|pinball|c-|p-)/.test(a.getAttribute('href')));return a&&a.getAttribute('href')})()")
        print('link',href)
        cdp.send('Animation.setPlaybackRate',{'playbackRate':0.15})
        pg.evaluate("h=>{const a=[...document.querySelectorAll('#app a')].find(x=>x.getAttribute('href')===h&&x.offsetParent);a.click()}",href)
        pg.wait_for_timeout(900);pg.screenshot(path=f'/tmp/ks/push_{tag}_mk.png')
        had=pg.evaluate("document.documentElement.classList.contains('ckpush')");print('mid ckpush',had)
        if not had:F+=1
        cdp.send('Animation.setPlaybackRate',{'playbackRate':1});pg.wait_for_timeout(2500)
        print('landed',pg.evaluate("location.hash"),pg.evaluate("document.documentElement.classList.contains('ckpush')"))
        # Level 2 row -> post
        pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3000)
        pg.evaluate("document.querySelector('.dpb').scrollIntoView({block:'start'})");pg.wait_for_timeout(500)
        cdp.send('Animation.setPlaybackRate',{'playbackRate':0.15})
        pg.evaluate("document.querySelectorAll('.dpb [data-dpk]')[2].click()")
        pg.wait_for_timeout(900);pg.screenshot(path=f'/tmp/ks/push_{tag}_l2.png')
        had=pg.evaluate("document.documentElement.classList.contains('ckpush')");print('mid ckpush l2',had)
        if not had:F+=1
        cdp.send('Animation.setPlaybackRate',{'playbackRate':1});pg.wait_for_timeout(2500)
        h=pg.evaluate("location.hash");print('landed',h)
        if not h.startswith('#post-'):F+=1
        # going back must not slide
        pg.go_back();pg.wait_for_timeout(1500);print('back ckpush',pg.evaluate("document.documentElement.classList.contains('ckpush')"))
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
