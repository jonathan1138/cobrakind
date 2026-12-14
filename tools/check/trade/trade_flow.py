"""Trade flow: offer a trade on a listing (baskets + find), the reply, the trade page, Deals, and an incoming trade with a counter.
   python3 tools/check/trade/trade_flow.py [light] [desktop]   (screenshots to /tmp/tr_*.png)"""
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;PH='desktop' not in sys.argv;tag=('l' if LT else 'k')+('p' if PH else 'd')
colls=[{'id':'cTest','name':'SNES shelf','desc':'','side':'have','vis':'private','created':1,'items':[{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1} for r in ['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','hw:snes:0']]}]
INIT="try{localStorage.setItem('ck-agg','[\"m:items\"]');localStorage.setItem('ck-colls',%s);localStorage.removeItem('ck-trades')}catch(e){}"%json.dumps(json.dumps(colls))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,PH,LT,INIT)
    shot=lambda n:pg.screenshot(path=f'/tmp/tr_{tag}_{n}.png')
    def tap(sel,wait=900):
        el=pg.locator(sel).first;el.scroll_into_view_if_needed();
        if PH:el.tap()
        else:el.click()
        pg.wait_for_timeout(wait)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    pg.evaluate("""(()=>{const P=[{id:777,side:'sell',item:'snes1849',href:'#g-snes-1849',title:'Super Mario World',ltitle:'Super Mario World, complete in box',sub:'SNES 1991',cat:'video-games',cond:1,condName:'Complete in box',ed:0,edName:'',price:120,open:0,note:'',deliver:'Pickup only',days:'30 days',photos:0,ts:Date.now()}];localStorage.setItem('ck-posts',JSON.stringify(P))})()""")
    pg.goto(BASE+'#home');pg.reload();pg.wait_for_timeout(1500)
    go(pg,'#m-aggregator',3000);go(pg,'#post-16vl4ci',2500)
    if PH:tap('.ppdock .btn',900);tap('.kindsw [data-kind=trade]',1500)   # phones: one button at the bottom, trade from its switch
    else:tap('[data-pa=trade]',1500)
    shot('1_builder')
    tap('[data-trbk]',1200);shot('2_baskets')
    pg.locator('[data-trpk]').nth(0).click();pg.wait_for_timeout(300);pg.locator('[data-trpk]').nth(3).click();pg.wait_for_timeout(300)
    tap('[data-trdone]',1200);shot('3_built')
    print('rows',pg.evaluate("[...document.querySelectorAll('#intm .trrow')].map(r=>r.innerText.replace(/\\s+/g,' '))"))
    tap('[data-trsend]',2800)
    t=pg.evaluate("JSON.stringify(JSON.parse(localStorage.getItem('ck-trades')||'[]').map(t=>({id:t.id,dir:t.dir,status:t.status,thread:t.thread,counter:t.counter})))");print('trades',t)
    T=json.loads(t);tid=[x for x in T if x['dir']=='out'][0]
    go(pg,'#messages-%s'%tid['thread'],1500);shot('4_chat')
    go(pg,'#trade-%s'%tid['id'],1500);shot('5_trade');pg.screenshot(path=f'/tmp/tr_{tag}_5_tradefull.png',full_page=True)
    go(pg,'#me-deals',2500);shot('6_deals');pg.screenshot(path=f'/tmp/tr_{tag}_6_dealsfull.png',full_page=True)
    T=json.loads(pg.evaluate("JSON.stringify(JSON.parse(localStorage.getItem('ck-trades')||'[]').map(t=>({id:t.id,dir:t.dir,status:t.status})))"));print('after deals',T)
    inc=[x for x in T if x['dir']=='in']
    if inc:
        go(pg,'#trade-%s'%inc[0]['id'],1800);shot('7_incoming');pg.screenshot(path=f'/tmp/tr_{tag}_7_incfull.png',full_page=True)
        if PH:
            pg.locator('.trtrack').first.evaluate("e=>e.scrollTo({left:e.clientWidth})");pg.wait_for_timeout(600);shot('7b_next')
        tap('[data-tra=counter]',1000);shot('8_counter')
        tap('#intm [data-go]',2800);shot('9_after_counter')
        print('incoming now',pg.evaluate("JSON.stringify(JSON.parse(localStorage.getItem('ck-trades')||'[]').filter(t=>t.dir==='in').map(t=>({status:t.status,cash:t.cash})))"))
        if pg.locator('[data-tra=confirm]').count():
            tap('[data-tra=confirm]',1800);print('at',pg.evaluate('location.hash'));shot('10_deal')
    print([e for e in errs if 'ERR_FAILED' not in e][:5])
