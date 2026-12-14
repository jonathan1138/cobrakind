import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
R=['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','pm:829','g:nes:334','g:nes:1100','g:snes:394','g:snes:1561','g:atari2600:7','g:atari2600:25','g:atari2600:62']
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1} for r in R]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for LT in [True,False]:
        t='l' if LT else 'k';ctx,pg,errs=page(b,True,LT,INIT);pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3000)
        pg.mouse.wheel(0,3000);pg.wait_for_timeout(1500)
        print(t,pg.evaluate("(()=>{const h=document.querySelector('.pfh'),hd=document.querySelector('header,#top,.top');const r=h.getBoundingClientRect();const cs=getComputedStyle(h);return [h.className,Math.round(r.top),Math.round(r.left),Math.round(r.right),cs.position,cs.top,cs.borderTopWidth,cs.borderRadius,cs.marginTop,hd?Math.round(hd.getBoundingClientRect().bottom):null]})()"))
        pg.screenshot(path='/tmp/ks/dock_%s.png'%t)
        print([e for e in errs if 'ERR_FAILED' not in e][:2]);ctx.close()
