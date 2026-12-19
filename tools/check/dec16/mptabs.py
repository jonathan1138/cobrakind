# Dec 16: market Reviews tab ladder + Top 100 bars + bold titles; desk light/dark, phone light
# (Dec 19) phones: Reviews is one list (.mprv1)
# (Dec 18) desktop Top 100 is now a podium (.mkpc) and rows (.mkr); phone keeps .mptrb
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph,light in [(False,True),(False,False),(True,True)]:
        T=('phone' if ph else 'desk')+('_light' if light else '_dark')
        ctx,pg,errs=page(b,ph,light,'');gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#games');pg.wait_for_timeout(3500)
        for tab in ['Top 100','Reviews']:
            pg.evaluate("(t)=>[...document.querySelectorAll('#band .mptabs .pill')].find(b=>b.textContent.trim()===t).click()",tab);pg.wait_for_timeout(1800)
            r=pg.evaluate("(()=>({bars:document.querySelectorAll('#band .mptrb').length+document.querySelectorAll('#band .mkpc,#band .mkr').length,rv:document.querySelectorAll('#band .mprvb2 [data-mprv],#band .mprv1[data-mprv]').length}))()");print(T,tab,r)
            if tab=='Top 100' and not r['bars']:F+=1
            if tab=='Reviews' and not r['rv']:F+=1
            pg.evaluate("document.querySelector('#band').scrollIntoView({block:'start'});scrollBy(0,-%d)"%(110 if ph else 120));pg.wait_for_timeout(1500)
            pg.screenshot(path=f'/tmp/ks/mpt_{T}_{tab.replace(" ","")}.png')
        pg.evaluate("document.querySelector('#band .mprvb2 [data-mprv],#band .mprv1[data-mprv]').click()");pg.wait_for_timeout(800);print('  opens',pg.evaluate("!!document.querySelector('.dsheet,[role=dialog]:not([hidden])')"))
        E=[e for e in errs if 'ERR_FAILED' not in e];print('  errs',E);F+=len(E);ctx.close()
    b.close()
print('FAILS',F)
