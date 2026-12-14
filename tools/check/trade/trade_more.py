"""Find an item for a trade, change an offer, withdraw it; series console picker; bold system cards. Screens to /tmp/tm_*.png"""
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
INIT="try{localStorage.setItem('ck-agg','[\"m:items\"]');localStorage.removeItem('ck-trades')}catch(e){}"
TR="JSON.stringify(JSON.parse(localStorage.getItem('ck-trades')||'[]').map(t=>({id:t.id,dir:t.dir,status:t.status,give:t.give.map(i=>i.t),cash:t.cash})))"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,INIT)
    def tap(sel,wait=900):
        el=pg.locator(sel).first;el.scroll_into_view_if_needed();el.tap();pg.wait_for_timeout(wait)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500);go(pg,'#m-aggregator',3000);go(pg,'#post-16vl4ci',2500)
    tap('[data-pa=trade]',1500);tap('[data-trfind]',1500);pg.screenshot(path='/tmp/tm_1_find.png')
    # search a market and pick the first item
    pg.locator('#mkq').fill('snes');pg.wait_for_timeout(700);pg.screenshot(path='/tmp/tm_2_mk.png')
    tap('#intm .mkrow',1500);pg.screenshot(path='/tmp/tm_3_finder.png')
    # a games market: pick a game from the finder
    pg.locator('#intm .sheethd .x').first.tap();pg.wait_for_timeout(500)
    tap('[data-pa=trade]',1500);tap('[data-trfind]',1500)
    pg.locator('#mkq').fill('snes');pg.wait_for_timeout(700)
    pg.locator('#intm .mkrow',has_text='Super Nintendo Entertainment').first.tap();pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/tm_3_finder.png')
    inp=pg.locator('#intm input[type=search], #intm #fdq').first;inp.fill('zelda');pg.wait_for_timeout(900);pg.screenshot(path='/tmp/tm_4_search.png')
    pg.locator('#intm #fdres > *').first.tap();pg.wait_for_timeout(1200);pg.screenshot(path='/tmp/tm_5_stage.png')
    tap('#asgo',1500);pg.screenshot(path='/tmp/tm_6_back.png')
    print('rows',pg.evaluate("[...document.querySelectorAll('#intm .trrow .trtx b')].map(b=>b.textContent)"))
    tap('[data-trcs=me]',600);tap('[data-trsend]',2600)
    print('sent',pg.evaluate(TR))
    T=json.loads(pg.evaluate(TR));t=T[0]
    go(pg,'#trade-%s'%t['id'],1500);pg.screenshot(path='/tmp/tm_7_trade.png')
    if pg.locator('[data-tra=edit]').count():
        tap('[data-tra=edit]',1500);pg.screenshot(path='/tmp/tm_8_edit.png');tap('[data-trsend]',2600);print('edited',pg.evaluate(TR))
    if pg.locator('[data-tra=withdraw]').count():
        tap('[data-tra=withdraw]',800);pg.screenshot(path='/tmp/tm_9_ask.png')
        pg.locator('.ckaskb .pgo, .ckaskb [data-ok], .ckaskb button.dz').last.tap();pg.wait_for_timeout(1000);print('withdrawn',pg.evaluate(TR));pg.screenshot(path='/tmp/tm_10_wd.png')
    go(pg,'#fr-disney',2500);pg.screenshot(path='/tmp/tm_11_series.png')
    tap('[data-frsys]:nth-child(3)',1200);pg.screenshot(path='/tmp/tm_12_series_pick.png')
    go(pg,'#consoles',2500);pg.screenshot(path='/tmp/tm_13_consoles.png')
    print([e for e in errs if 'ERR_FAILED' not in e][:5])
