# Dec 16: pop-up cards rise from the bottom on phones (the #intm card and the .dsbg history sheet); redraws don't replay it
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg);cdp=ctx.new_cdp_session(pg);cdp.send('Animation.enable')
        pg.goto(BASE+'#modern');pg.wait_for_timeout(3500)
        t=pg.evaluate("(()=>{const e=[...document.querySelectorAll('#band .mpst')].find(x=>x.offsetParent);if(!e)return null;e.scrollIntoView({block:'center'});return e.className})()");print('tile',t)
        pg.wait_for_timeout(400);cdp.send('Animation.setPlaybackRate',{'playbackRate':0.25})
        # (Dec 18) markets open on Recent now: the tiles are on Stats
        pg.evaluate("(()=>{if(!document.querySelector('#band .mpst')){const t=document.querySelector('#band [data-mpt=act]');if(t)t.click()}})()");pg.wait_for_timeout(1500)
        pg.evaluate("[...document.querySelectorAll('#band .mpst')].find(x=>x.offsetParent).click()");pg.wait_for_timeout(250)
        r=pg.evaluate("(()=>{const m=document.getElementById('intm'),s=m.querySelector('.sheet');return [m.hidden,m.classList.contains('ckopen'),s&&getComputedStyle(s).animationName,s&&Math.round(s.getBoundingClientRect().top)]})()");print(light,'mid',r)
        if r[0] or not r[1] or r[2]!='ckshup':F+=1
        pg.screenshot(path='/tmp/ks/su_%s.png'%('l' if light else 'd'))
        cdp.send('Animation.setPlaybackRate',{'playbackRate':1});pg.wait_for_timeout(900)
        r2=pg.evaluate("(()=>{const m=document.getElementById('intm'),s=m.querySelector('.sheet');return [m.classList.contains('ckopen'),s&&Math.round(s.getBoundingClientRect().top),innerHeight]})()");print('end',r2)
        if r2[0]:F+=1
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
