import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
R=['pm:829','g:snes:1674','g:nes:334','g:snes:1671','g:snes:1887','g:snes:340','g:nes:1100','g:snes:394']
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1} for r in R]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
M="(()=>{const p=document.querySelector('.pfh'),r=document.querySelector('.pfr'),cs=getComputedStyle(p),cr=getComputedStyle(r);return [cs.borderTopLeftRadius,cs.borderBottomLeftRadius,cr.borderRadius,getComputedStyle(r.querySelector('.pfrf')).borderRadius,p.className]})()"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for LT in [True,False]:
        t='l' if LT else 'k';ctx,pg,errs=page(b,True,LT,INIT);pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3000)
        print(t,'rest',pg.evaluate(M));pg.screenshot(path='/tmp/ks/A_%s_rest.png'%t)
        pg.evaluate("window.scrollTo(0,99999)");pg.wait_for_timeout(1500);pg.evaluate("document.querySelector('.pfscroll')&&(document.querySelector('.pfscroll').scrollTop=120)");pg.wait_for_timeout(600)
        print(t,'dock',pg.evaluate(M));pg.screenshot(path='/tmp/ks/A_%s_dock.png'%t)
        print([e for e in errs if 'ERR_FAILED' not in e][:2]);ctx.close()
