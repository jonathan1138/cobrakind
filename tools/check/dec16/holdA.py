# Dec 16: Holdings card (mock A) on baskets: white card, grey preview column, lines to the edges; light + dark; a second basket too
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
I=lambda r:{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1}
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[I(r) for r in ['pm:1062','g:snes:1674','g:nes:334']]},
 {'id':'zb','name':'Zelda basket','desc':'','side':'have','vis':'sale','sale':{'mode':'pieces','price':'set'},'created':2,'items':[I('g:snes:1674'),I('g:nes:334')]},
 {'id':'ww','name':'Rocky collection','desc':'','side':'want','vis':'private','created':4,'items':[I('pm:829')]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,True,light,INIT);gfonts.use(pg)
        for bk in ['mystuff','zb','ww']:
            pg.goto(BASE+'#basket-'+bk);pg.wait_for_timeout(3000)
            r=pg.evaluate("(()=>{const p=document.querySelector('.pfw>.pfh');if(!p)return null;const s=p.querySelector('.pfsplit'),v=p.querySelector('.bxsvw');const pr=p.getBoundingClientRect();return [getComputedStyle(p).backgroundColor,v&&getComputedStyle(v).backgroundColor,s&&Math.round(s.getBoundingClientRect().left-pr.left),s&&Math.round(pr.right-s.getBoundingClientRect().right)]})()")
            print(light,bk,r)
            if r is None:F+=1;continue
            if r[2] is not None and (r[2]>2 or r[3]>2):F+=1
            pg.evaluate("const p=document.querySelector('.pfw>.pfh');p.scrollIntoView({block:'start'});scrollBy(0,-130)");pg.wait_for_timeout(600)
            pg.screenshot(path=f'/tmp/ks/hA_{"l" if light else "d"}_{bk}.png')
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
