import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
mk=lambda i,n,rs,side='have':{'id':i,'name':n,'desc':'','side':side,'vis':'private','created':1,'items':[{'ref':r,'cond':'','note':'','photos':[],'added':1} for r in rs]}
colls=[mk('zb','Zelda basket',['g:snes:1674','g:nes:334']),mk('wl','Rocky collection',['g:snes:1671'],'want')]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for W in (340,393):
      for LT in [False,True]:
        ctx,pg,errs=page(b,True,LT,INIT);pg.set_viewport_size({'width':W,'height':844})
        for id in ['zb','wl']:
            pg.goto(BASE+'#basket-'+id);pg.wait_for_timeout(2500)
            r=pg.evaluate("(()=>{const A=[...document.querySelectorAll('.pfacts .pfa')];return [A.map(a=>a.innerText.replace(/\\n/g,' / ')).join(' | '),A.map(a=>Math.round(a.querySelector('span').getBoundingClientRect().top)).join(',')]})()")
            print(W,LT,id,r)
            pg.evaluate("document.querySelector('.pfacts').scrollIntoView({block:'center'})");pg.wait_for_timeout(300)
            if id=='zb':pg.screenshot(path='/tmp/ks/bd_%d_%s.png'%(W,'l' if LT else 'k'),clip={'x':0,'y':250,'width':W,'height':300})
            pg.locator('.pfmore>summary').tap();pg.wait_for_timeout(300);pg.locator('[data-pfbd]').tap();pg.wait_for_timeout(800);print('   header:',pg.evaluate("document.querySelector('.cbt').innerText"),pg.evaluate("document.querySelector('.cbt').getAttribute('aria-expanded')"))
        print([e for e in errs if 'ERR_FAILED' not in e][:2]);ctx.close()
