# Dec 16: market panel tinted (B) live; dark-mode lift on Search. Screens: panel desk light/dark, phone light; search desk/phone dark + light
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph,light in [(False,True),(False,False),(True,True),(True,False)]:
        T=('phone' if ph else 'desk')+('_light' if light else '_dark')
        ctx,pg,errs=page(b,ph,light,'');gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#games');pg.wait_for_timeout(3500)
        # (Dec 18) markets open on Recent now; this check is about the Stats tiles
        pg.evaluate("(()=>{const t=document.querySelector('#band [data-mpt=act]');if(t)t.click()})()");pg.wait_for_timeout(1500)
        r=pg.evaluate("(()=>{const p=document.querySelector('#band .hotb.mpb'),t=document.querySelectorAll('#band .mpst');return {rad:getComputedStyle(p).borderTopLeftRadius,tiles:t.length,tint:t[1]?getComputedStyle(t[1]).backgroundImage.slice(0,40):''}})()");print(T,'panel',r)
        if not r['tiles'] or 'gradient' not in r['tint']:F+=1
        pg.evaluate("document.querySelector('#band').scrollIntoView({block:'start'});scrollBy(0,-%d)"%(110 if ph else 120));pg.wait_for_timeout(700);pg.screenshot(path=f'/tmp/ks/pnl_{T}.png')
        pg.goto(BASE+'#search');pg.wait_for_timeout(3000)
        c=pg.evaluate("(()=>{const q=s=>{const e=document.querySelector(s);return e?getComputedStyle(e).backgroundColor:null};return [getComputedStyle(document.body).backgroundColor,q('.srpage label.favsrch'),q('.srpage .srres')]})()");print('  search',c)
        pg.screenshot(path=f'/tmp/ks/srch_{T}.png')
        E=[e for e in errs if 'ERR_FAILED' not in e];print('  errs',E);F+=len(E);ctx.close()
    b.close()
print('FAILS',F)
