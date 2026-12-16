# Dec 16: dark-mode rise everywhere + map rows; screenshots across pages (phone dark), map light+dark
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
W=[{"ref":"g:snes:1887","c":1,"e":0,"at":1,"t":"Zelda"}]
INIT="try{if(!localStorage.getItem('ck-watch'))localStorage.setItem('ck-watch',%s)}catch(e){}"%json.dumps(json.dumps(W))
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,INIT);gfonts.use(pg)
    for h in ['home','watchlist','baskets','messages','g-snes-1887','search','games','blotter']:
        pg.goto(BASE+'#'+h);pg.wait_for_timeout(2600);pg.evaluate("scrollTo(0,0)");pg.wait_for_timeout(300);pg.screenshot(path=f'/tmp/ks/rise_{h}.png')
    E=[e for e in errs if 'ERR_FAILED' not in e];print('errs',E);F+=len(E);ctx.close()
    for light in [True,False]:
        for ph in [True,False]:
            ctx,pg,errs=page(b,ph,light,'');gfonts.use(pg)
            if not ph:pg.set_viewport_size({'width':1280,'height':900})
            pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3000)
            pg.evaluate("document.querySelector('.dpb .mapcta,.mapcta').click()");pg.wait_for_timeout(2500)
            r=pg.evaluate("(()=>{const r=document.querySelector('.maprows .maprow');return r?getComputedStyle(r).backgroundColor:null})()");print('map',ph,light,r);F+=not r
            pg.screenshot(path=f'/tmp/ks/rise_map_{"phone" if ph else "desk"}_{"l" if light else "d"}.png')
            E=[e for e in errs if 'ERR_FAILED' not in e];F+=len(E);ctx.close()
    b.close()
print('FAILS',F)
