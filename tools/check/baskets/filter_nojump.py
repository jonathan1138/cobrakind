import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
R=['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','pm:829','g:nes:334','g:nes:1100','g:snes:394','g:snes:1561','g:atari2600:7']
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1} for r in R]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
M="(()=>{const p=document.querySelector('.pfh'),c=document.querySelector('[data-pffil].on')||document.querySelector('.pfchips .on');return [Math.round(scrollY),Math.round(p.getBoundingClientRect().top),Math.round(p.getBoundingClientRect().height),p.className,document.querySelectorAll('.pfr').length,Math.round(document.querySelector('[data-pffil=all]').getBoundingClientRect().top)]})()"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,INIT);pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3000)
    for state in ['rest','dock']:
        if state=='dock':
            for i in range(120):
                pg.evaluate("window.scrollBy(0,10)");pg.wait_for_timeout(15)
                if pg.evaluate(M)[1]<=66:break
            pg.wait_for_timeout(1200)
        print(state,'before',pg.evaluate(M))
        for f in ['up','dn','all','dn','all']:
            el=pg.locator('[data-pffil=%s]'%f)
            if not el.count():print('no',f);continue
            el.first.tap()
            seq=[pg.evaluate(M)]
            for k in range(4):pg.wait_for_timeout(120);seq.append(pg.evaluate(M))
            print(state,f,seq[0],'->',seq[-1])
    print(errs)
