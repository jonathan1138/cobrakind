# Performance and market data on your baskets (JD, Dec 14): beside the basket on wide screens, a sheet on phones, tiles on desktop Baskets
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
R0=[['g:snes:1887',180,'Complete in box'],['g:snes:1671',95,'Cart only'],['g:snes:1674',0,'Complete in box'],['g:snes:340',60,'Cart only'],['g:nes:334',120,'Complete in box'],['hw:snes:0',75,'Good'],['pm:829',1400,'Shopped']]
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[dict(ref=r,cond=c,note='',photos=[],added=1,**({'paid':p} if p else {})) for r,p,c in R0]},
 {'id':'wl','name':'Zelda I want','desc':'','side':'want','vis':'private','created':2,'items':[{'ref':'g:nes:2092','cond':'','note':'','photos':[],'added':1},{'ref':'g:snes:1887','cond':'','note':'','photos':[],'added':1}]}]
INIT="try{localStorage.setItem('ck-colls',%s);localStorage.setItem('ck-pfview','list')}catch(e){}"%json.dumps(json.dumps(colls))
SHOT='--shots' in sys.argv;ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,False,False,INIT);pg.set_viewport_size({'width':1440,'height':1000})
    pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(4500)
    chk(pg.locator('.pfw.pfwide>.pfperf').count()==1,'aside beside the basket')
    chk(pg.locator('.pfperf .pfpt').count()==6,'six tiles')
    chk(pg.locator('.pfperf .pfpmk').count()==2,'two markets')
    chk(not pg.locator('.pfpl').is_visible(),'no sheet link on wide')
    chk(pg.locator('.pfmx').count()==7,'market line on each holding')
    pg.locator('[data-pfr="1Y"]').click();pg.wait_for_timeout(3000)
    chk('past year' in pg.locator('.pfperf .pfph').inner_text(),'range follows the header chips')
    pg.goto(BASE+'#basket-wl');pg.wait_for_timeout(4000)
    chk('Buy-now cost' in pg.locator('.pfperf').inner_text(),'want list gets buy-side tiles')
    chk('Lowest ask' in pg.locator('.pfmx').first.inner_text(),'want rows show lowest ask')
    if SHOT:pg.screenshot(path='/tmp/ks/perf_wl.png',full_page=True)
    pg.goto(BASE+'#baskets');pg.wait_for_timeout(4000)
    chk(pg.locator('.bkperf').count()==0,'no tiles row on the Baskets tab (Dec 14)')
    pg.locator('[data-stperf]').click();pg.wait_for_timeout(4000);chk(pg.locator('.pfpsh .pfpt').count()==6,'Performance button opens the sheet')
    if SHOT:pg.screenshot(path='/tmp/ks/perf_tab.png',full_page=True)
    print('  errs',errs);ctx.close()
    ctx,pg,errs=page(b,True,False,INIT);pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3500)
    chk(pg.locator('.pfperf').count()==0,'no aside on phone')
    pg.locator('[data-pfperf]').click();pg.wait_for_timeout(4000)
    chk(pg.locator('.pfpsh .pfpt').count()==6,'phone sheet tiles');chk(pg.locator('.pfpsh .pfpmk').count()==2,'phone sheet markets')
    if SHOT:
        pg.screenshot(path='/tmp/ks/perf_ph1.png')
        pg.evaluate("document.querySelector('.pfpsh').scrollTop=900");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ks/perf_ph2.png')
    print('  errs',errs);ctx.close();b.close()
print('ALL PASS' if ok else 'SOME FAIL')
