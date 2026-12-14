import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
R=['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','pm:829','g:nes:334','g:nes:1100','g:snes:394']
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1} for r in R]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
M="""(()=>{const e=document.querySelector('.book.gbk')||document.querySelector('#band.mpband .hotb.mpb')||document.querySelector('.pfw>.pfh');const h=document.querySelector('body>header');const r=e.getBoundingClientRect(),cs=getComputedStyle(e);
 return {el:e.className.slice(0,40),top:+r.top.toFixed(2),hdr:+h.getBoundingClientRect().bottom.toFixed(2),l:Math.round(r.left),w:Math.round(r.width),bt:cs.borderTopWidth,bc:cs.borderTopColor,rad:cs.borderTopLeftRadius,sh:cs.boxShadow.slice(0,40),bg:cs.backgroundColor}})()"""
PAGES=sys.argv[2:] or ['#basket-mystuff','#g-snes-1674','#games']
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    LT=sys.argv[1]=='l'
    ctx,pg,errs=page(b,True,LT,INIT);pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    for h in PAGES:
        go(pg,h,3500);print(h,'rest',pg.evaluate(M));pg.screenshot(path='/tmp/ks/p3_%s_%s_rest.png'%(sys.argv[1],h[1:].replace('-','')))
        for i in range(120):
            pg.evaluate("window.scrollBy(0,10)");pg.wait_for_timeout(15)
            if pg.evaluate(M)['top']<=66:break
        pg.wait_for_timeout(1200);print(h,'dock',pg.evaluate(M));pg.screenshot(path='/tmp/ks/p3_%s_%s_dock.png'%(sys.argv[1],h[1:].replace('-','')))
        pg.evaluate("window.scrollTo(0,0)");pg.wait_for_timeout(1200)
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
