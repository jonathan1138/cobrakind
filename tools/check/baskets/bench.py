# Desktop Baskets workbench (JD, Dec 14): search, add, remove, switch basket, condition; phone keeps the single column
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
R=['g:snes:1887','g:snes:1671']
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1} for r in R]},
 {'id':'lot1','name':'SNES lot','desc':'','side':'have','vis':'private','created':2,'items':[{'ref':'g:snes:1671','cond':'Cart only','note':'','photos':[],'added':1}]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
SHOT='--shots' in sys.argv
ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for LT in [False,True]:
        ctx,pg,errs=page(b,False,LT,INIT);pg.set_viewport_size({'width':1440,'height':1000})
        pg.goto(BASE+'#baskets');pg.wait_for_timeout(2600)
        chk(pg.locator('#bkwb').count()==1,'bench shows on desktop')
        w=pg.evaluate("document.querySelector('.bkw3').getBoundingClientRect().width");chk(w>1100,'page is wide: %d'%w)
        tb=pg.evaluate("[...document.querySelectorAll('.bkwbt:not(.nw)>span>b')].map(b=>b.textContent).join('|')");chk(tb=='All my stuff|SNES lot','tabs: '+tb)
        pg.fill('#bkwbq','zelda link');pg.wait_for_timeout(4000)
        n=pg.locator('#bkwbr [data-wbadd]').count();chk(n>=6,'results: %d'%n)
        first=pg.evaluate("document.querySelector('#bkwbr .bkwbi b').textContent");print('  first:',first)
        pg.wait_for_timeout(1500);chk(pg.evaluate("[...document.querySelectorAll('#bkwbr .bkwbth')].filter(t=>t.innerHTML).length")>=4,'thumbs fill in')
        # add to All my stuff
        pg.locator('#bkwbr [data-wbadd]').nth(0).click();pg.wait_for_timeout(2500)
        cnt=pg.evaluate("JSON.parse(localStorage.getItem('ck-colls')).find(c=>c.all).items.length");chk(cnt==3,'added to All my stuff: %d'%cnt)
        chk(pg.locator('.bkwbl .bkwbi.new').count()==1,'shows as just added')
        chk(pg.locator('#bkwbr .bkwbad.on').count()>=1,'result shows a tick')
        chk(pg.evaluate("document.querySelector('#bkwbq').value")=='zelda link','search kept after add')
        chk('3 items' in pg.evaluate("document.querySelector('.bkall2').innerText"),'All my stuff card updates')
        # switch to lot, add
        pg.locator('.bkwbt[data-wbt="lot1"]').click();pg.wait_for_timeout(2500)
        pg.locator('#bkwbr [data-wbadd]:not(.on)').nth(0).click();pg.wait_for_timeout(2500)
        C=pg.evaluate("JSON.parse(localStorage.getItem('ck-colls'))");lot=[c for c in C if c['id']=='lot1'][0];al=[c for c in C if c.get('all')][0]
        chk(len(lot['items'])==2,'added to the lot');chk(all(any(j['ref']==i['ref'] for j in al['items']) for i in lot['items']),'everything in the lot is in All my stuff')
        if SHOT and not LT: pg.evaluate("scrollTo(0,0)");pg.screenshot(path='/tmp/ks/bench_lot_k.png',full_page=True)
        # condition picker
        pg.wait_for_timeout(1500);chk(pg.locator('.bkwbl select.bkwbcs').count()>=1,'condition picker loads')
        # remove from the lot via x
        pg.locator('.bkwbl [data-wbrm]').nth(0).click();pg.wait_for_timeout(2500)
        C=pg.evaluate("JSON.parse(localStorage.getItem('ck-colls'))");lot=[c for c in C if c['id']=='lot1'][0]
        chk(len(lot['items'])==1,'removed from the lot')
        chk(pg.locator('.bkwbgo').inner_text()=='Sell These','Sell These shows for a staged lot')
        pg.locator('.bkwbt[data-wbt="mystuff"]').click();pg.wait_for_timeout(2000)
        if SHOT: pg.evaluate("scrollTo(0,0)");pg.screenshot(path='/tmp/ks/bench_%s.png'%('l' if LT else 'k'),full_page=True)
        print('  errs',errs);ctx.close()
    # phone: single column, no bench
    ctx,pg,errs=page(b,True,False,INIT);pg.goto(BASE+'#baskets');pg.wait_for_timeout(2600)
    chk(pg.locator('#bkwb').count()==0,'no bench on phone')
    chk(pg.evaluate("getComputedStyle(document.querySelector('.bkstat')).display")=='none','no header stats on phone')
    chk(pg.evaluate("getComputedStyle(document.querySelector('.bkrow3')).display")=='block','phone stacks')
    if SHOT: pg.screenshot(path='/tmp/ks/bench_phone_k.png',full_page=True)
    print('  errs',errs);ctx.close()
    ctx,pg,errs=page(b,True,True,INIT);pg.goto(BASE+'#baskets');pg.wait_for_timeout(2600)
    if SHOT: pg.screenshot(path='/tmp/ks/bench_phone_l.png',full_page=True)
    ctx.close();b.close()
print('ALL PASS' if ok else 'SOME FAIL')
