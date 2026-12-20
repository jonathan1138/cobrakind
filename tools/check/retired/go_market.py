"""New basket with Go to market (JD, Dec 14): Create opens Add, adding something opens the Go live sheet with the price, Post puts it on the market.
   python3 tools/check/baskets/go_market.py [light]   (screenshots /tmp/ks/gm_*.png)"""
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;tag='l' if LT else 'k'
EMPTY="try{localStorage.setItem('ck-agg','[\"m:items\"]');localStorage.removeItem('ck-colls');localStorage.removeItem('ck-trades')}catch(e){}"
CO="JSON.parse(localStorage.getItem('ck-colls')||'[]').filter(c=>!c.all).map(c=>c.name+':'+c.vis+':'+c.items.length+':'+(c.goMkt?'pending':'-')+':'+JSON.stringify(c.sale||{}).slice(0,60)).join(' | ')"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,LT,EMPTY)
    def tap(sel,wait=900):
        el=pg.locator(sel).first;el.scroll_into_view_if_needed();el.tap();pg.wait_for_timeout(wait)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    for side in ['have','want']:
        go(pg,'#collections',1800);tap('[data-newcoll]' if side=='have' else '[data-newwant]',900)
        pg.fill('#ncn','GM '+side);tap('[data-nv=mkt]',300)
        print(side,'options',pg.evaluate("[...document.querySelectorAll('#ncvis b')].map(x=>x.innerText)"),'| note',pg.evaluate("document.querySelector('#ncvn').innerText"),'| btn',pg.evaluate("document.querySelector('#ncgo').innerText"))
        pg.locator('#ncvis').scroll_into_view_if_needed();pg.screenshot(path='/tmp/ks/gm_%s_%s_new.png'%(tag,side))
        tap('#ncgo',1800);print(' after create:',pg.evaluate("location.hash"),'| sheet',pg.evaluate("document.querySelector('#intm').hidden?'none':(document.querySelector('#intm h2')||{}).innerText"),'|',pg.evaluate(CO))
        pg.fill('#mkq','Madness');pg.wait_for_timeout(2500);pg.locator('#mkright [data-fi]').nth(0).tap();pg.wait_for_timeout(1500)
        tap('#asgo',900);tap('#ssave',2000)
        print(' after save sheet:',pg.evaluate("document.querySelector('#intm').hidden?'none':(document.querySelector('#intm h2')||{}).innerText"),'|',pg.evaluate(CO))
        pg.screenshot(path='/tmp/ks/gm_%s_%s_golive.png'%(tag,side))
        tap('[data-glgo]',1800);print(' after post:',pg.evaluate("document.querySelector('#intm').hidden?'none':(document.querySelector('#intm h2')||{}).innerText"),'|',pg.evaluate(CO))
        pg.screenshot(path='/tmp/ks/gm_%s_%s_live.png'%(tag,side))
        go(pg,'#collections',1500);go(pg,pg.evaluate("'#basket-'+JSON.parse(localStorage.getItem('ck-colls')).find(c=>c.name=='GM %s').id"%side),1800)
        print(' reopen sheet:',pg.evaluate("document.querySelector('#intm').hidden?'none':'open'"))
    print(errs)
