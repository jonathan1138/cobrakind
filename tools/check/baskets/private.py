"""Private listings (Dec 12): items in your private baskets and showcases are private listings; make one public from My listings,
   its listing page or the basket page; it then shows on its item's board, tagged; make it private again.  screens /tmp/pv_*.png"""
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;PH='desktop' not in sys.argv;tag=('l' if LT else 'k')+('p' if PH else 'd')
colls=[{'id':'mpriv','name':'Garage shelf','desc':'','side':'have','vis':'private','created':1,'items':[{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1} for r in ['g:snes:1674','g:snes:340']]},
       {'id':'mshow','name':'Pinball room','desc':'','side':'have','vis':'show','created':2,'items':[{'ref':'g:snes:1887','cond':'Loose','note':'','photos':[],'added':1}]}]
INIT="try{localStorage.setItem('ck-colls',%s);localStorage.removeItem('ck-posts')}catch(e){}"%json.dumps(json.dumps(colls))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,PH,LT,INIT)
    shot=lambda n,full=False:pg.screenshot(path=f'/tmp/pv_{tag}_{n}.png',full_page=full)
    tap=lambda sel,w=900:(pg.locator(sel).first.scroll_into_view_if_needed(),pg.locator(sel).first.tap() if PH else pg.locator(sel).first.click(),pg.wait_for_timeout(w))
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    go(pg,'#me-posts',2500);shot('1_myposts',True)
    print('private rows',pg.evaluate("[...document.querySelectorAll('.mypost.pv .mpt')].map(a=>a.getAttribute('href')+' '+a.innerText.replace(/\\s+/g,' '))"))
    go(pg,'#post-bkmprivx0',2000);shot('2_private')
    print('private page',pg.evaluate("[document.querySelector('.ppside').textContent,document.querySelector('.ppprice').innerText.replace(/\\s+/g,' '),document.querySelector('.ppbk2 em').textContent,[...document.querySelectorAll('.ppacts .pa')].map(a=>a.textContent)]"))
    go(pg,'#g-snes-1674',2500);print('board before',pg.evaluate("[...document.querySelectorAll('#app .bktag')].map(a=>a.textContent.trim())"))
    go(pg,'#post-bkmprivx0',2000);tap('[data-pubkey]',900);shot('3_sheet')
    tap('#intm [data-go]',1800);print('after public',pg.evaluate("[document.querySelector('.ppside').textContent,[...document.querySelectorAll('.ppacts .pa')].map(a=>a.textContent)]"))
    go(pg,'#g-snes-1674',2500);print('board after',pg.evaluate("[...document.querySelectorAll('#app .bktag')].map(a=>a.textContent.trim())"))
    go(pg,'#basket-mpriv',2500);shot('4_basket',True)
    print('basket buttons',pg.evaluate("[...document.querySelectorAll('.pfr [data-pubkey], .pfr .lst, .bxtile [data-pubkey], .bxtile .lst')].map(a=>a.textContent.trim())"))
    go(pg,'#me-posts',2500);print('public rows',pg.locator('.bkpcrow:not(.pv)').count(),'private rows',pg.locator('.mypost.pv').count());shot('5_myposts2',True)
    print([e for e in errs if 'ERR_FAILED' not in e][:5])
