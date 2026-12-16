# Dec 16: a second want at the same price adds to quantity (no second post); quantity stepper; ×N on Blotter and Level 2
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
def post(pg,price,qty=1):
    pg.evaluate("(()=>{const b=document.querySelector('.deal [data-act=\"a\"]')||document.querySelector('[data-act=\"a\"]');b.click()})()");pg.wait_for_timeout(900)
    pg.fill('#intm [data-f="price"]',str(price));pg.wait_for_timeout(200)
    for _ in range(qty-1):pg.click('#intm [data-qty="1"]');pg.wait_for_timeout(120)
    pg.evaluate("document.querySelector('#intm [data-go]').click()");pg.wait_for_timeout(1800)
    try:pg.evaluate("(()=>{const m=document.querySelector('.celebg,.shov');if(m)m.remove()})()")
    except Exception:pass
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,'');gfonts.use(pg)
    pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3000)
    post(pg,61);n1=pg.evaluate("JSON.parse(localStorage.getItem('ck-posts')).length")
    pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(2500)
    post(pg,61,2)
    P=pg.evaluate("JSON.parse(localStorage.getItem('ck-posts')).map(p=>[p.price,p.qty])");print('posts',n1,P)
    if len(P)!=1 or P[0][1]!=3:F+=1
    t=pg.evaluate("[...document.querySelectorAll('.toast,#toast')].map(x=>x.textContent).join('|')");print('toast',t)
    pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3000)
    me=pg.evaluate("[...document.querySelectorAll('.dpb .dpme')].map(x=>x.textContent.replace(/\\s+/g,' ').trim())");print('L2 mine',me)
    if not any('×3' in x for x in me):F+=1
    pg.goto(BASE+'#me-posts');pg.wait_for_timeout(2500)
    r=pg.evaluate("[...document.querySelectorAll('.mypost .qtyb')].map(x=>x.textContent)");print('blotter',r)
    if '×3' not in r:F+=1
    pg.screenshot(path='/tmp/ks/qty_blotter.png')
    pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(2500)
    pg.evaluate("(()=>{const b=document.querySelector('.deal [data-act=\"a\"]')||document.querySelector('[data-act=\"a\"]');b.click()})()");pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('#intm .pqty').scrollIntoView({block:'center'})");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ks/qty_form.png')
    e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e)
    b.close()
print('FAILS',F)
