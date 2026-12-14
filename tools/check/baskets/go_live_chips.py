import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
R=['g:gc:%d'%k for k in (1,)]
colls=[{'id':'zb','name':'Zelda basket','desc':'','side':'have','vis':'private','created':1,'items':[{'ref':r,'cond':'','note':'','photos':[],'added':1} for r in ['g:snes:1674','g:nes:334','g:snes:1671','pm:829']]},
 {'id':'at','name':'Atari carts','desc':'','side':'have','vis':'private','created':1,'items':[{'ref':'g:atari2600:%d'%k,'cond':'','note':'','photos':[],'added':1} for k in (7,25,62)]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,INIT);pg.goto(BASE+'#basket-zb');pg.wait_for_timeout(3000)
    pg.locator('[data-bkgo]').first.tap();pg.wait_for_timeout(900)
    on=lambda: pg.evaluate("[...document.querySelectorAll('.glsec [data-glo].on')].map(b=>b.innerText).join(',')")
    print('start',on())
    for v in ['0.1','-0.1','0','0.05','-0.05']:
        pg.locator('.glsec [data-glo="%s"]'%v).tap();pg.wait_for_timeout(300);print(v,on(),pg.evaluate("[...document.querySelectorAll('[data-glpi]')].map(i=>i.value).join(',')"))
    pg.locator('[data-glpi]').nth(0).fill('77');pg.wait_for_timeout(200);print('after edit',on())
    print(pg.evaluate("document.querySelector('.glhint').innerHTML"),'|',pg.evaluate("document.querySelector('.gltot span').innerText"))
    pg.locator('.glsec [data-glo="0.1"]').tap();pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ks/chips.png')
    pg.goto(BASE+'#basket-at');pg.wait_for_timeout(2500);pg.locator('[data-bkgo]').first.tap();pg.wait_for_timeout(900)
    pg.locator('[data-glm=lot]').tap();pg.wait_for_timeout(600)
    if not pg.locator('#gllp').count():pg.locator('[data-gllot]').first.tap();pg.wait_for_timeout(500)
    lon=lambda: pg.evaluate("[...document.querySelectorAll('.glpct [data-glo].on')].map(b=>b.innerText.replace(/\\n/g,' ')).join(',')")
    print('lot start',lon())
    for v in ['0.1','-0.1','0','0.05']:
        pg.locator('.glpct [data-glo="%s"]'%v).tap();pg.wait_for_timeout(300);print('lot',v,lon())
    pg.locator('[data-glst="1"]').tap();pg.wait_for_timeout(300);print('after step',lon())
    print(errs)
