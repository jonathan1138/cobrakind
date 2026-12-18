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
        
        href=pg.evaluate("(()=>{const a=[...document.querySelectorAll('#app a[href^=\"#\"]')].find(a=>a.offsetParent&&/^#(games|modern|pinball|c-|p-)/.test(a.getAttribute('href')));return a&&a.getAttribute('href')})()")
        print('link',href)
        cdp.send('Animation.setPlaybackRate',{'playbackRate':0.5})
        pg.evaluate("h=>{const a=[...document.querySelectorAll('#app a')].find(x=>x.getAttribute('href')===h&&x.offsetParent);a.click()}",href)
        
        try:
            pg.wait_for_selector('#ckpushn',state='attached',timeout=2500);seen=True;pg.wait_for_timeout(150)
        except Exception:seen=False
        pg.screenshot(path=f'/tmp/ks/push_{tag}_mk.png')
        had=seen;print('mid ckpush',had)
        if not had:F+=1
        cdp.send('Animation.setPlaybackRate',{'playbackRate':1});pg.wait_for_timeout(2500)
        print('landed',pg.evaluate("location.hash"),pg.evaluate("!!document.getElementById('ckpushn')"))
        # market list -> item
        pg.goto(BASE+'#games');pg.wait_for_timeout(3000)
        # (Dec 18) markets open on Recent now; this step is about a list row, so use Stats as before
        pg.evaluate("(()=>{const t=document.querySelector('#band [data-mpt=act]');if(t)t.click()})()");pg.wait_for_timeout(1500)
        hh=pg.evaluate("(()=>{const a=[...document.querySelectorAll('#app a[href^=\"#g-\"]')].find(a=>a.offsetParent);a.scrollIntoView({block:'center'});return a.getAttribute('href')})()");print('item link',hh)
        pg.wait_for_timeout(300);cdp.send('Animation.setPlaybackRate',{'playbackRate':0.5})
        pg.evaluate("h=>{[...document.querySelectorAll('#app a')].find(x=>x.getAttribute('href')===h&&x.offsetParent).click()}",hh)
        
        try:
            pg.wait_for_selector('#ckpushn',state='attached',timeout=2500);seen=True;pg.wait_for_timeout(150)
        except Exception:seen=False
        pg.screenshot(path=f'/tmp/ks/push_{tag}_it.png')
        had=seen;print('mid item',had)
        if not had:F+=1
        cdp.send('Animation.setPlaybackRate',{'playbackRate':1});pg.wait_for_timeout(2500)
        # Level 2 row -> post
        pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3000)
        pg.evaluate("document.querySelector('.dpb').scrollIntoView({block:'start'})");pg.wait_for_timeout(500)
        cdp.send('Animation.setPlaybackRate',{'playbackRate':0.5})
        pg.evaluate("document.querySelectorAll('.dpb [data-dpk]')[2].click()")
        
        try:
            pg.wait_for_selector('#ckpushn',state='attached',timeout=2500);seen=True;pg.wait_for_timeout(150)
        except Exception:seen=False
        pg.screenshot(path=f'/tmp/ks/push_{tag}_l2.png')
        had=seen;print('mid ckpush l2',had)
        if not had:F+=1
        cdp.send('Animation.setPlaybackRate',{'playbackRate':1});pg.wait_for_timeout(2500)
        h=pg.evaluate("location.hash");print('landed',h)
        if not h.startswith('#post-'):F+=1
        # going back must not slide
        pg.go_back();pg.wait_for_timeout(1500);print('back ckpush',pg.evaluate("!!document.getElementById('ckpushn')"))
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
