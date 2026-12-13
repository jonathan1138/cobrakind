"""Basket page look: binder (private, All my stuff) and shelf (showcase, for sale, someone else's).
   python3 tools/check/baskets/new_look.py [light] [desktop]   (screenshots to /tmp/ks/bx_*.png)"""
import sys,json;sys.path.insert(0,'/home/claude/work/arcade/tests')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;PH='desktop' not in sys.argv;tag=('l' if LT else 'k')+('p' if PH else 'd')
R=['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','hw:snes:0','g:nes:100','pm:1']
mk=lambda i,n,v,rs,extra={}:{'id':i,'name':n,'desc':'','side':'have','vis':v,'created':1,'items':[{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1} for r in rs],**extra}
colls=[mk('shelf','SNES shelf','show',R[:5],{'desc':'The games I grew up with, all complete in box.'}),mk('keep','Garage finds','private',R[4:]),mk('forsale','Mario lot','sale',R[:3],{'sale':{'ask':190,'pieces':True}})]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,PH,LT,INIT)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    for h in ['coll-mystuff','coll-keep','coll-shelf','coll-forsale']:
        go(pg,'#'+h,2200);pg.screenshot(path='/tmp/ks/bx_%s_%s.png'%(tag,h.split('-')[1]),full_page=True)
        print(h,pg.evaluate("[document.querySelector('.bkx')?.className,document.querySelectorAll('.bxr').length,document.querySelectorAll('.bxtile').length,(document.querySelector('.bxmeta')||{}).innerText]"))
    go(pg,'#coll-mystuff',1800);pg.locator('.bxr .bxm summary').first.click();pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ks/bx_%s_menu.png'%tag)
    print('menu',pg.evaluate("[...document.querySelectorAll('.bxr .bxm[open] .bxmenu > *')].map(b=>b.innerText).join('|')"))
    pg.locator('.bxr .bxt').first.click();pg.wait_for_timeout(800);print('detail',pg.evaluate("(document.querySelector('#intm h2,#intm .dtt,#intm b')||{}).innerText"))
    pg.goto(BASE+'#collections');pg.wait_for_timeout(1500);pg.locator('[data-cf="who:sale"]').first.click();pg.wait_for_timeout(1500)
    pg.locator('a[href^="#basket-"]:not([href="#basket-forsale"]):not([href="#basket-shelf"])').first.click();pg.wait_for_timeout(2200);pg.screenshot(path='/tmp/ks/bx_%s_visitor.png'%tag,full_page=True)
    print('visitor',pg.evaluate("location.hash"),pg.evaluate("[document.querySelector('.bkx')?.className,document.querySelectorAll('.bxtile').length,(document.querySelector('.bxprice')||{}).innerText]"))
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
