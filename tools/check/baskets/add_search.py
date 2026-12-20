"""Add to basket searches items with the Search tab's own rules (JD, Dec 14: "Madness" found 91 in Search, nothing when adding).
   python3 tools/check/baskets/add_search.py [light]   (screenshots /tmp/ks/as_*.png)"""
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;tag='l' if LT else 'k'
EMPTY="try{localStorage.setItem('ck-agg','[\"m:items\"]');localStorage.removeItem('ck-colls');localStorage.removeItem('ck-trades')}catch(e){}"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,LT,EMPTY)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    for q in ['Madness','zelda 1991','stern']:
        go(pg,'#search',2500);pg.fill('#srq',q);pg.wait_for_timeout(1500)
        n1=pg.evaluate("document.querySelectorAll('.srlist > a').length");s1=pg.evaluate("document.querySelector('#srsum').innerText")
        first=pg.evaluate("[...document.querySelectorAll('.srlist > a b')].slice(0,5).map(x=>x.innerText)")
        go(pg,'#collections',1800);el=pg.locator('[data-stadd]').first;el.scroll_into_view_if_needed();el.tap();pg.wait_for_timeout(1500)
        pg.fill('#mkq',q);pg.wait_for_timeout(2500)
        hd=pg.evaluate("(document.querySelector('#mkright .mkph')||{}).innerText")
        f2=pg.evaluate("[...document.querySelectorAll('#mkright [data-fi] b')].slice(0,5).map(x=>x.innerText)")
        print(q,'| search:',s1,'| add sheet:',hd,'| same top5:',first==f2)
        pg.screenshot(path='/tmp/ks/as_%s_%s.png'%(tag,q.split()[0]))
        pg.keyboard.press('Escape');pg.evaluate("document.querySelector('#intm').hidden=true")
    # tap the first Madness result and add it
    go(pg,'#collections',1800);el=pg.locator('[data-stadd]').first;el.tap();pg.wait_for_timeout(1500)
    pg.fill('#mkq','Madness');pg.wait_for_timeout(2500)
    pg.locator('#mkright [data-fi]').nth(0).tap();pg.wait_for_timeout(1500)
    print('stage:',pg.evaluate("(document.querySelector('#as-h')||{}).innerText"),'|',pg.evaluate("(document.querySelector('.pitem b')||{}).innerText"),'| conds',pg.locator('[data-cd]').count())
    pg.screenshot(path='/tmp/ks/as_%s_stage.png'%tag)
    pg.locator('#asgo').tap();pg.wait_for_timeout(1500);pg.locator('[data-adsave]').tap();pg.wait_for_timeout(1200)  # (Dec 19 late) Add returns to the builder; Save there
    print('saved:',pg.evaluate("JSON.parse(localStorage.getItem('ck-colls')||'[]').map(c=>c.name+':'+c.items.map(i=>i.ref).join(',')).join(' | ')"))
    print(errs)
