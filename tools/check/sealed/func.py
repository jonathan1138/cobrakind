import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,'');gfonts.use(pg);pg.set_viewport_size({'width':420,'height':912})
    pg.goto(BASE+'#pkse-704190');pg.wait_for_timeout(3500)
    pg.evaluate("document.querySelector('[data-wl]').click()");pg.wait_for_timeout(800)
    pg.goto(BASE+'#watchlist');pg.wait_for_timeout(3500)
    t=pg.evaluate("document.querySelector('#app').innerText.includes('Ultra-Premium Collection [Day]')");print('watchlist has it',t);F+=not t
    pg.goto(BASE+'#search');pg.wait_for_timeout(2500);pg.fill('#srq','30th celebration');pg.wait_for_timeout(2500)
    r=pg.evaluate("[...document.querySelectorAll('#srout a')].slice(0,8).map(a=>a.innerText.replace(/\\s+/g,' ').slice(0,70))");print('search',r);F+=not any('Pokémon set' in x for x in r)
    pg.goto(BASE+'#pkse-704190');pg.wait_for_timeout(3000)
    # post a want from the item page
    ok=pg.evaluate("(()=>{const b=document.querySelector('.deal [data-act=\"a\"]')||document.querySelector('[data-act=\"a\"]');if(!b)return 0;b.click();return 1})()");pg.wait_for_timeout(1000)
    print('want sheet',ok,pg.evaluate("!!document.querySelector('#intm:not([hidden]) [data-f=\"price\"]')"))
    pg.goto(BASE+'#pokemon');pg.wait_for_timeout(3000)
    for v in ['item','box','all']:
        pg.evaluate(f"document.querySelector('[data-xs=\"pokemon:{v}\"]').click()");pg.wait_for_timeout(300)
        print(v,pg.evaluate("[...document.querySelectorAll('.brquick a b')].map(b=>b.textContent)"))
    pg.evaluate("document.querySelector('[data-xs=\"pokemon:box\"]').click()");pg.wait_for_timeout(300)
    pg.evaluate("[...document.querySelectorAll('.brquick a')].find(a=>a.textContent.includes('Elite Trainer')).click()");pg.wait_for_timeout(3000)
    print('etb page',pg.evaluate("location.hash"),pg.evaluate("(document.querySelector('[data-pkk].on')||{}).textContent"),pg.evaluate("(document.querySelector('#pksres .agn')||{}).textContent"))
    print('errors',[e for e in errs if 'ERR_FAILED' not in e][:5]);F+=len([e for e in errs if 'ERR_FAILED' not in e])
    ctx.close();b.close()
print('FAILS',F)
