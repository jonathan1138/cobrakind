# JD Dec 15: Baskets page sections fold on phones (remembered), never on desktop; Selling / Want cards about half the All my stuff card
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
I=lambda r:{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1}
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[I('pm:1062'),I('pm:829')]},
 {'id':'zb','name':'Zelda basket','desc':'','side':'have','vis':'sale','sale':{'mode':'pieces','price':'set'},'created':2,'items':[I('g:snes:1674'),I('g:nes:334')]},
 {'id':'ww','name':'Rocky collection','desc':'','side':'want','vis':'private','created':4,'items':[I('pm:829')]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
H="(()=>{const h=s=>{const e=document.querySelector(s);return e?Math.round(e.getBoundingClientRect().height):0};return {all:h('.bkall2'),row:h('.bkr2'),c2:[...document.querySelectorAll('.bkc2>*')].filter(e=>e.getClientRects().length).length}})()"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,INIT+"try{localStorage.removeItem('ck-bkfold')}catch(e){}" if False else INIT);pg.goto(BASE+'#baskets');pg.wait_for_timeout(3000)
    pg.evaluate("localStorage.removeItem('ck-bkfold')");pg.reload();pg.wait_for_timeout(3000)
    R=pg.evaluate(H);chk(R['row']<=R['all']*0.55 and R['row']>=60,f"phone: basket card {R['row']}px, about half of All my stuff {R['all']}px")
    pg.locator('[data-bkfold=c2]').tap();pg.wait_for_timeout(400);R2=pg.evaluate(H)
    chk(R2['c2']==1 and pg.get_attribute('[data-bkfold=c2]','aria-expanded')=='false','phone: Selling folds to its header')
    pg.reload();pg.wait_for_timeout(3000);chk(pg.evaluate(H)['c2']==1,'phone: stays folded after a reload')
    pg.locator('[data-bkfold=c2]').tap();pg.wait_for_timeout(400);chk(pg.evaluate(H)['c2']>1,'phone: opens again')
    pg.locator('[data-bkfold=c3]').tap();pg.wait_for_timeout(400);ctx.close()
    ctx,pg,errs=page(b,False,False,INIT);pg.goto(BASE+'#baskets');pg.wait_for_timeout(3000)
    pg.evaluate("localStorage.setItem('ck-bkfold',JSON.stringify({c1:true,c2:true,c3:true}))");pg.reload();pg.wait_for_timeout(3000)
    V=pg.evaluate("[...document.querySelectorAll('.bkcol')].map(c=>[...c.children].filter(e=>e.getClientRects().length).length)")
    T=pg.evaluate("[...document.querySelectorAll('.bkcol')].map(c=>Math.round(c.getBoundingClientRect().height))")
    chk(all(v>1 for v in V) and max(T)-min(T)<=2,f'desktop: never folds, columns equal height {V} {T}')
    print('errs',[e for e in errs if 'ERR_FAILED' not in e]);b.close()
print('ALL PASS' if ok else 'SOME FAIL')
