import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
mk=lambda i,n,rs,side='have',vis='private':{'id':i,'name':n,'desc':'','side':side,'vis':vis,'created':1,'items':[{'ref':r,'cond':'','note':'','photos':[],'added':1} for r in rs]}
colls=[mk('zb','Zelda basket',['g:snes:1674','g:nes:334']),mk('wl','Rocky collection',['g:snes:1671'],'want')]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for LT in [False,True]:
        ctx,pg,errs=page(b,True,LT,INIT);t='l' if LT else 'k'
        J=lambda e:pg.evaluate(e)
        for id in ['zb','wl']:
            pg.goto(BASE+'#basket-'+id);pg.wait_for_timeout(2500)
            print(id,'staged:',J("document.querySelector('.pfb .pfk').innerText.replace(/\\s+/g,' ')"),'| acts:',J("[...document.querySelectorAll('.pfacts .pfa')].map(b=>b.innerText).join('|')"))
            pg.screenshot(path='/tmp/ks/rn_%s_%s_staged.png'%(t,id))
            pg.locator('[data-pfset]').tap();pg.wait_for_timeout(500)
            print('  toggle:',J("(()=>{const i=document.querySelector('#bkshow');return [i.closest('label').innerText.replace(/\\s+/g,' '),i.checked]})()"))
            pg.locator('#bkshow').evaluate("i=>i.click()");pg.wait_for_timeout(900)
            print('  after off:',J("JSON.parse(localStorage.getItem('ck-colls')).find(c=>c.id==='%s').vis"%id),J("document.querySelector('.pfb .pfk').innerText.replace(/\\s+/g,' ')"))
            pg.locator('#bkshow').evaluate("i=>i.click()");pg.wait_for_timeout(900)
            print('  after on:',J("JSON.parse(localStorage.getItem('ck-colls')).find(c=>c.id==='%s').vis"%id))
            pg.goto(BASE+'#basket-'+id);pg.wait_for_timeout(2000)
            pg.locator('[data-bkgo]').tap();pg.wait_for_timeout(800);print('  sheet:',J("document.querySelector('#gl-h').innerText"),'|',J("document.querySelector('.glnote').innerText.slice(-70)"))
            pg.locator('[data-glgo]').tap();pg.wait_for_timeout(1500)
            print('  live:',J("document.querySelector('.pfb .pfk').innerText.replace(/\\s+/g,' ')"));pg.screenshot(path='/tmp/ks/rn_%s_%s_live.png'%(t,id))
            pg.locator('[data-bkpull]').tap();pg.wait_for_timeout(700);print('  ask:',J("document.querySelector('#ckask').innerText.replace(/\\s+/g,' ')"))
            pg.locator('#ckask button',has_text='Cancel listings').click();pg.wait_for_timeout(1200);print('  after cancel:',J("document.querySelector('.pfb .pfk').innerText.replace(/\\s+/g,' ')"))
        print([e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
