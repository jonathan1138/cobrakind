import sys,time;sys.path.insert(0,'.')
from harness import *
from playwright.sync_api import sync_playwright
PAGES=['games','modern','funko','fx-minis','fx-plush','arcade','phones','pokemon','mtg','cars','pinball']
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,'');pg.goto(BASE);pg.wait_for_timeout(1500)
    for h in PAGES:
        t=time.time();go(pg,h,500)
        try:pg.wait_for_selector('#band .mptabs',timeout=25000)
        except Exception as e:print(h,'NO MARKET PAGE',pg.evaluate("(document.querySelector('#band')||{}).innerHTML||'no band'")[:200]);continue
        dt=time.time()-t
        tiles=pg.evaluate("[...document.querySelectorAll('#band .mpst b')].map(e=>e.textContent).join(' | ')")
        res={}
        for tab in ('top','st','rv'):
            pg.evaluate(f"document.querySelector('[data-mpt={tab}]').click()");pg.wait_for_timeout(700)
            res[tab]=pg.evaluate("document.querySelectorAll('#band .hrow, #band .lvl').length")
        top1=None
        pg.evaluate("document.querySelector('[data-mpt=top]').click()");pg.wait_for_timeout(600)
        top1=pg.evaluate("(()=>{const a=document.querySelector('#band .hrow.mptr .hti');return a?[a.getAttribute('href'),a.querySelector('b').textContent]:null})()")
        note=pg.evaluate("!!document.querySelector('[data-mpempty]')")
        pg.evaluate("document.querySelector('[data-mpt=act]').click()");pg.wait_for_timeout(400)
        print(f"{h:9} {dt:4.1f}s tiles[{tiles}] top={res['top']} trends={res['st']} reviews={res['rv']} first={top1} note={note}")
        if top1:
            go(pg,top1[0][1:],2500);print('   item page ok:',pg.evaluate("!!document.querySelector('.book.gbk')"),pg.evaluate("scrollY"))
    print(errs);b.close()
