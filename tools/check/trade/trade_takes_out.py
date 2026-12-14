"""Trade flow: offer a trade on a listing (baskets + find), the reply, the trade page, Deals, and an incoming trade with a counter.
   python3 tools/check/trade/trade_flow.py [light] [desktop]   (screenshots to /tmp/tr_*.png)"""
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;PH='desktop' not in sys.argv;tag=('l' if LT else 'k')+('p' if PH else 'd')
colls=[{'id':'cTest','name':'SNES shelf','desc':'','side':'have','vis':'private','created':1,'items':[{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1} for r in ['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','hw:snes:0']]}]
INIT="try{localStorage.setItem('ck-agg','[\"m:items\"]');localStorage.setItem('ck-colls',%s);localStorage.removeItem('ck-trades')}catch(e){}"%json.dumps(json.dumps(colls))
PH,LT,tag=True,False,'g'
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,PH,LT,INIT)
    def tap(sel,wait=900):
        el=pg.locator(sel).first;el.scroll_into_view_if_needed();el.tap();pg.wait_for_timeout(wait)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    go(pg,'#m-aggregator',3000);go(pg,'#post-16vl4ci',2500)
    tap('.ppdock .btn',900);tap('.kindsw [data-kind=trade]',1500);tap('[data-trbk]',1200)
    pg.locator('[data-trpk]').nth(0).click();pg.wait_for_timeout(300);pg.locator('[data-trpk]').nth(3).click();pg.wait_for_timeout(300)
    tap('[data-trdone]',1200);tap('[data-trsend]',3000)
    T=json.loads(pg.evaluate("localStorage.getItem('ck-trades')"));t=T[0];print('trade',t['status'],[g.get('src') for g in t['give']])
    for k in range(10):
        pg.wait_for_timeout(1500);t=json.loads(pg.evaluate("localStorage.getItem('ck-trades')"))[0]
        if t['status']!='pending':break
    print('their answer',t['status'])
    go(pg,'#messages-%s'%t['thread'],1500);print(pg.evaluate("document.querySelector('.thpane .flow').innerText.replace(/\\s+/g,' ').slice(0,120)"))
    sold=lambda:pg.evaluate("JSON.parse(localStorage.getItem('ck-colls'))[0].items.map(i=>i.sold?1:0).join('')")
    if pg.locator('.flow [data-trx^=\"acccnt\"]').count():tap('.flow [data-trx^=\"acccnt\"]',1500)
    if pg.locator('.flow [data-trx^=\"confirm\"]').count():tap('.flow [data-trx^=\"confirm\"]',1500)
    print('after confirm',pg.evaluate("location.hash"),'sold',sold(),'gone',pg.evaluate("localStorage.getItem('ck-gone')"))
    go(pg,'#messages-%s'%t['thread'],1500);tap('.flow [data-fds]',600);tap('.flow [data-fds]',600);tap('.flow a.fb.ok',1500)
    pg.locator('[role=radio]').nth(3).tap();pg.wait_for_timeout(200);tap('[data-ds="done"]',1200)
    print('after done sold',sold(),'gone',pg.evaluate("localStorage.getItem('ck-gone')"))
    go(pg,'#basket-cTest',1800);pg.screenshot(path='/tmp/ks/bk.png');print('basket visible items',pg.evaluate("document.querySelectorAll('.pfr,.bxtile').length"),pg.evaluate("(document.querySelector('.clfoot')||{}).innerText"))
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
