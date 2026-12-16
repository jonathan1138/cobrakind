# Dec 16: Reviews ladder, Watchlist mini markets (phones), listing strip; phone + desk, light + dark
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
W=[{"ref":"g:snes:1887","c":1,"e":0,"at":1,"t":"Zelda"},{"ref":"g:snes:1888","c":0,"e":0,"at":2,"t":"x"}]
INIT="try{if(!localStorage.getItem('ck-watch'))localStorage.setItem('ck-watch',%s)}catch(e){}"%json.dumps(json.dumps(W))
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in [True,False]:
     for light in [False,True]:
        T=('phone' if ph else 'desk')+'_'+('light' if light else 'dark')
        ctx,pg,errs=page(b,ph,light,INIT);gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3000);pg.evaluate("document.querySelector('.dpb [data-dpk=r1]').click()");pg.wait_for_timeout(3500)
        s=pg.evaluate("(()=>{const e=document.querySelector('.lpsx');return e?e.innerText.replace(/\\s+/g,' '):null})()");print('  listing',s);F+=not s
        if s:pg.evaluate("document.querySelector('.lpsx').scrollIntoView({block:'center'})");pg.wait_for_timeout(500);pg.screenshot(path=f'/tmp/ks/lp_{T}.png')
        pg.goto(BASE+'#g-snes-1887-reviews');pg.wait_for_timeout(3500)
        r=pg.evaluate("(()=>{const c=document.querySelector('.rvb');if(!c)return null;return {rows:[...c.querySelectorAll('.hmr')].filter(x=>x.offsetHeight).length,hd:c.querySelector('.dph').innerText.replace(/\\s+/g,' '),pills:c.querySelectorAll('.dpact>*').length}})()")
        print(T,'reviews',r);F+=not r
        if r:
            pg.evaluate("document.querySelector('.rvb').scrollIntoView({block:'start'});scrollBy(0,-70)");pg.wait_for_timeout(2000);pg.screenshot(path=f'/tmp/ks/rv_{T}.png')
            n0=pg.evaluate("document.querySelector('.rvb [data-rvag]').textContent");pg.evaluate("document.querySelector('.rvb [data-rvag]').click()");pg.wait_for_timeout(900)
            n1=pg.evaluate("(document.querySelector('.rvb [data-rvag]')||{}).textContent");print('  agree',n0,'->',n1);F+=n0==n1
            pg.evaluate("document.querySelector('.rvb [data-rvk]').click()");pg.wait_for_timeout(900);print('  opens review',pg.evaluate("!!document.querySelector('.dsheet,.rvsheet,[role=dialog]:not([hidden])')"))
        pg.goto(BASE+'#watchlist');pg.wait_for_timeout(3000)
        w=pg.evaluate("[...document.querySelectorAll('.wlr .wlrow')].map(r=>{const x=r.querySelector('.wsx');return x&&x.offsetHeight?x.innerText.replace(/\\s+/g,' '):'(hidden)'})")
        print('  watch',w[:3]);pg.screenshot(path=f'/tmp/ks/wl_{T}.png')
        if ph and (not w or w[0]=='(hidden)'):F+=1
        if not ph and w and w[0]!='(hidden)':F+=1
        E=[e for e in errs if 'ERR_FAILED' not in e];print('  errs',E);F+=len(E)
        ctx.close()
    b.close()
print('FAILS',F)
