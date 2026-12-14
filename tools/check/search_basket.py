"""Search rows: the basket button beside the watchlist star opens Add to a basket (All my stuff first) and marks the row.
   python3 tools/check/search_basket.py [light] [desktop]"""
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;PH='desktop' not in sys.argv;tag=('l' if LT else 'k')+('p' if PH else 'd')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,PH,LT,"try{localStorage.removeItem('ck-colls')}catch(e){}")
    pg.goto(BASE+'#search');pg.wait_for_timeout(2000)
    q=pg.locator('input[type=search],#sq,input').first;q.fill('zelda');pg.wait_for_timeout(1800)
    print('rows with basket',pg.evaluate("document.querySelectorAll('[data-bref]').length"),'stars',pg.evaluate("document.querySelectorAll('[data-wref]').length"))
    pg.screenshot(path='/tmp/ks/sb_%s_1.png'%tag)
    el=pg.locator('[data-bref]').first;el.scroll_into_view_if_needed();(el.tap() if PH else el.click());pg.wait_for_timeout(1500)
    print('hash',pg.evaluate('location.hash'),'sheet',pg.evaluate("(document.querySelector('#intm h2')||{}).innerText"),'| conds',pg.evaluate("[...document.querySelectorAll('#intm [data-cd],#intm [data-acd]')].map(b=>b.innerText).join(',')"))
    pg.screenshot(path='/tmp/ks/sb_%s_2.png'%tag)
    btn=pg.locator('#intm .sheetft .pgo').last;print('go btn',btn.inner_text());btn.click();pg.wait_for_timeout(1200)
    print('after: on',pg.evaluate("document.querySelector('[data-bref]').classList.contains('on')"),'stuff',pg.evaluate("JSON.parse(localStorage.getItem('ck-colls')).find(c=>c.all).items.map(i=>i.ref+' '+i.cond)"))
    pg.screenshot(path='/tmp/ks/sb_%s_3.png'%tag)
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
