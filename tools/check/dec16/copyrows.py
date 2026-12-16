# Dec 16: copy-to-a-basket pick rows are white cards (risen in dark)
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
I=lambda r:{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1}
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[I(r) for r in ['pm:1062','g:snes:1674','g:nes:334']]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,True,light,INIT);gfonts.use(pg)
        pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3500)
        ok=pg.evaluate("(()=>{const b=document.querySelector('[data-bkcm],[data-bkcm2],[data-pfcopy]');if(!b)return false;b.click();return true})()")
        pg.wait_for_timeout(1000)
        r=pg.evaluate("[...document.querySelectorAll('#intm .trpk')].map(e=>getComputedStyle(e).backgroundColor)");print(light,ok,r)
        if not r or len(set(r))!=1:F+=1
        pg.screenshot(path='/tmp/ks/cp_%s.png'%('l' if light else 'd'))
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
