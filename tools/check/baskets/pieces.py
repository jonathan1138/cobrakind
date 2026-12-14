"""Basket pieces are listings (Dec 12): basket page cards open the piece's listing; listing tag and buttons (pieces / whole-only);
   item board rows and Aggregator rows tagged; your own pieces in My listings; the request sheet doesn't move as the price changes.
   python3 tools/check/baskets/pieces.py [light] [desktop]   screens to /tmp/bp_*.png"""
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;PH='desktop' not in sys.argv;tag=('l' if LT else 'k')+('p' if PH else 'd')
colls=[{'id':'mTest','name':'My SNES extras','desc':'','side':'have','vis':'sale','sale':{'pieces':True},'created':1,'items':[{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1} for r in ['g:snes:1674','g:snes:340']]}]
INIT="try{localStorage.setItem('ck-agg','[\"m:items\"]');localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,PH,LT,INIT)
    shot=lambda n,full=False:pg.screenshot(path=f'/tmp/bp_{tag}_{n}.png',full_page=full)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    go(pg,'#basket-b1',3000);shot('1_basket',True)
    print('b1 card links',pg.evaluate("[...document.querySelectorAll('.pfr .pft2, .bxtile .bxt')].slice(0,4).map(a=>a.getAttribute('href'))"),'listing pills',pg.locator('.pfr .lst, .bxtile .lst').count())
    go(pg,'#post-bkb1x3',2500);shot('2_piece')
    print('piece',pg.evaluate("[document.querySelector('.ppside').textContent,document.querySelector('.ppprice').innerText.replace(/\\s+/g,' '),(document.querySelector('.ppbk2')||{}).innerText,[...document.querySelectorAll('.ppacts .pa')].map(a=>a.textContent),(document.querySelector('.ppdock')||{}).innerText]"))
    # request sheet: price changes in place
    if PH:
        pg.locator('.ppdock [data-pa=buy]').first.tap()
    else:
        pg.locator('.ppacts [data-pa=buy]').first.click()
    pg.wait_for_timeout(900)
    r0=pg.evaluate("[document.querySelector('#intm .sheet').getBoundingClientRect().top,document.querySelector('#ctm').value,document.querySelector('#ctpn').textContent]")
    pg.locator('#ctp').fill('');pg.locator('#ctp').type('20',delay=60);pg.wait_for_timeout(300)
    r1=pg.evaluate("[document.querySelector('#intm .sheet').getBoundingClientRect().top,document.querySelector('#ctm').value,document.querySelector('#ctpn').textContent,document.querySelector('[data-send]').textContent]")
    print('sheet before',r0);print('sheet after ',r1);shot('3_sheet')
    pg.locator('#intm [data-close]').first.click();pg.wait_for_timeout(300)
    go(pg,'#post-bkb2x3',2500);shot('4_whole')
    print('whole',pg.evaluate("[document.querySelector('.ppprice').innerText.replace(/\\s+/g,' '),[...document.querySelectorAll('.ppacts .pa')].map(a=>a.textContent+' '+(a.getAttribute('href')||'')),(document.querySelector('.ppdock')||{}).innerText]"))
    go(pg,'#g-snes-1674',3000)
    print('board tags',pg.evaluate("[...document.querySelectorAll('#app .bktag')].map(a=>a.textContent.trim()).slice(0,4)"))
    go(pg,'#m-aggregator',3500)
    for k in range(5):pg.mouse.wheel(0,1200);pg.wait_for_timeout(300)
    print('aggregator basket rows',pg.locator('#band .bkpart').count())
    go(pg,'#me-posts',2500);shot('5_myposts',True)
    print('my basket pieces',pg.evaluate("[...document.querySelectorAll('.bkpcrow .mpt')].map(a=>a.getAttribute('href')+' '+a.innerText.replace(/\\s+/g,' '))"))
    print([e for e in errs if 'ERR_FAILED' not in e][:5])
