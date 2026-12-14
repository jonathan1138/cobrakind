import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
R=['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','pm:829']
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1} for r in R]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for LT in [False,True]:
        ctx,pg,errs=page(b,True,LT,INIT);pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3000)
        pg.evaluate("document.querySelector('.pfh').scrollIntoView()");pg.wait_for_timeout(400)
        pg.screenshot(path='/tmp/ks/hold_%s.png'%('l' if LT else 'k'))
        # swipe actions still work
        pg.locator('.pfr .pfm summary').first.click();pg.wait_for_timeout(400)
        print(LT,[e for e in errs if 'ERR_FAILED' not in e][:2]);ctx.close()
