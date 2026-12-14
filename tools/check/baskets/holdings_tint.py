import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
mk=lambda i,n,rs,side='have',extra={}:{'id':i,'name':n,'desc':'','side':side,'vis':'private','created':1,'items':[{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1} for r in rs],**extra}
colls=[mk('mystuff','All my stuff',['g:snes:1674','pm:829'],extra={'all':1}),mk('zb','Zelda basket',['g:snes:1674','g:nes:334']),mk('wl','Rocky collection',['g:snes:1671'],'want')]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for LT in [False,True]:
        t='l' if LT else 'k';ctx,pg,errs=page(b,True,LT,INIT)
        for id in ['mystuff','zb','wl']:
            pg.goto(BASE+'#basket-'+id);pg.wait_for_timeout(2500)
            pg.evaluate("document.querySelector('.pfh').scrollIntoView({block:'center'})");pg.wait_for_timeout(300)
            r=pg.evaluate("(()=>{const h=document.querySelector('.pfh').getBoundingClientRect(),b=document.querySelector('.pfb').getBoundingClientRect();return [Math.max(0,b.top),Math.min(844,h.bottom)]})()")
            pg.screenshot(path='/tmp/ks/t3_%s_%s.png'%(t,id),clip={'x':0,'y':0,'width':390,'height':844})
        pg.goto(BASE+'#basket-zb');pg.wait_for_timeout(2200);pg.locator('[data-additem]').first.tap();pg.wait_for_timeout(1200)
        pg.fill('#mkq','Madness');pg.wait_for_timeout(2500);pg.locator('#mkright [data-fi]').nth(0).tap();pg.wait_for_timeout(1500)
        print(t,'labels',pg.evaluate("[...document.querySelectorAll('#intm .plab')].map(x=>x.innerText).join(' | ')"))
        pg.screenshot(path='/tmp/ks/t3_%s_stage.png'%t)
        pg.locator('#asgo').tap();pg.wait_for_timeout(900);print(t,'more',pg.evaluate("document.querySelector('[data-more]').innerText"))
        pg.screenshot(path='/tmp/ks/t3_%s_sess.png'%t)
        print([e for e in errs if 'ERR_FAILED' not in e][:2]);ctx.close()
