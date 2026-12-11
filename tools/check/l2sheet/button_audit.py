import sys,json;sys.path.insert(0,'.')
from harness import *
from playwright.sync_api import sync_playwright
init=open('/tmp/seed.js').read()
R=['welcome','m-items','pinball','pinball-all','pmakers','peras','pgenres','pm-852','pm-20-market','games','p-snes','arcade','phones','funko','pokemon','mtg','cars','car-ford-mustang','search','watchlist','baskets','me-posts','me-deals','me-profile','messages']
J="""(()=>{const out=[];const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'};
document.querySelectorAll('#app button, #app a.pbtn, #app a.btn, #app a.hmbtn, #app [role=button], #app a.bkbtn, #intm button, #intm a.pbtn, .dsheet button').forEach(e=>{if(!vis(e))return;if(e.closest('#tabbar,header'))return;const c=getComputedStyle(e),r=e.getBoundingClientRect();
out.push({cls:(e.tagName.toLowerCase()+'.'+[...e.classList].join('.')),h:Math.round(r.height),w:Math.round(r.width),fs:c.fontSize,fw:c.fontWeight,pad:c.paddingTop+' '+c.paddingLeft,br:c.borderRadius,t:(e.textContent||'').trim().slice(0,28)})});return out})()"""
res={}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,init);pg.goto(BASE);pg.wait_for_timeout(1200)
    for h in R:
        try:go(pg,h,1800)
        except Exception as e:print('fail',h);continue
        for x in pg.evaluate(J):x['page']=h;res.setdefault(x['cls'],[]).append(x)
    # chat + deal
    go(pg,'messages',1200);th=pg.evaluate("(document.querySelector('a[href^=\"#messages-\"]')||{}).getAttribute?.('href')")
    if th:
        go(pg,th[1:],1500)
        for x in pg.evaluate(J):x['page']='thread';res.setdefault(x['cls'],[]).append(x)
        pg.evaluate("document.querySelector('[data-cdeal]')&&document.querySelector('[data-cdeal]').click()");pg.wait_for_timeout(1500)
        dl=pg.evaluate("(document.querySelector('a[href^=\"#deal-\"]')||{}).getAttribute?.('href')");print('deal',dl)
        if dl:
            go(pg,dl[1:],1500);pg.screenshot(path='/tmp/deal.png',full_page=True)
            for x in pg.evaluate(J):x['page']='deal';res.setdefault(x['cls'],[]).append(x)
    # join sheet
    go(pg,'pm-852',1500);pg.evaluate("(document.querySelector('.joinrow, [data-join], .jnbar button')||{click(){}}).click()");pg.wait_for_timeout(800)
    for x in pg.evaluate(J):x['page']='joinsheet';res.setdefault(x['cls'],[]).append(x)
    pg.screenshot(path='/tmp/join.png')
    b.close()
json.dump(res,open('/tmp/audit.json','w'))
rows=[]
for k,L in res.items():
    hs=sorted(set(x['h'] for x in L));fs=sorted(set(x['fs'] for x in L))
    rows.append((k,len(L),hs[:6],fs,sorted(set(x['fw'] for x in L)),L[0]['t'],sorted(set(x['page'] for x in L))[:4]))
rows.sort(key=lambda r:-r[1])
for r in rows:print(r)
