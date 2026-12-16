"""Go live sheet (JD, Dec 14): "Post this basket as:" each item / all as a lot in one row; Prices: Open to price or trade / Set a price.
   Set a price + lot opens the lot price step (fair value, % under and over); pieces get a price line each plus "Set them all to" % buttons.
   Open to price or trade posts listings with no price, shown as Open to price or trade on the item's board.
   python3 tools/check/baskets/go_live2.py [light]   (screenshots /tmp/ks/g2_*.png)"""
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;tag='l' if LT else 'k'
mk=lambda i,n,rs,side='have':{'id':i,'name':n,'desc':'','side':side,'vis':'private','created':1,'items':[{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1+k} for k,r in enumerate(rs)]}
colls=[mk('zb','Zelda basket',['g:snes:1674','g:nes:334','g:snes:1671']),mk('at','Atari carts',['g:atari2600:%d'%k for k in (7,25,62)]),mk('op','Open one',['g:snes:1887','g:snes:340'])]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
C="(id=>{const c=JSON.parse(localStorage.getItem('ck-colls')).find(c=>c.id===id);return [c.vis,c.sale&&c.sale.mode,c.sale&&c.sale.price,c.sale&&c.sale.ask,c.items.map(i=>i.ask||'-').join(',')]})"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,LT,INIT)
    def tap(sel,wait=600):
        el=pg.locator(sel).first;el.scroll_into_view_if_needed();el.tap();pg.wait_for_timeout(wait)
    J=lambda e:pg.evaluate(e)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    # pieces, set a price, master %, edit one line
    go(pg,'#basket-zb',2200);tap('[data-bkgo]',900)
    print('title',J("document.querySelector('#gl-h').innerText"),'| as:',J("[...document.querySelectorAll('[data-glm]')].map(b=>b.innerText+(b.disabled?' (off)':'')).join(' / ')"),'| hint',J("(document.querySelector('.glhint')||{}).innerText"))
    print('row tops',J("[...document.querySelectorAll('.glmode.gl2')].map(g=>[...g.children].map(b=>Math.round(b.getBoundingClientRect().top)).join('/'))"))
    pg.screenshot(path='/tmp/ks/g2_%s_pieces.png'%tag,full_page=False)
    tap('[data-glo="0.05"]',500);print('5% over prices',J("[...document.querySelectorAll('[data-glpi]')].map(i=>i.value).join(',')"),'| total',J("document.querySelector('.gltot').innerText.replace(/\\s+/g,' ')"))
    pg.locator('[data-glpi]').nth(1).fill('99');pg.wait_for_timeout(300);print('after edit',J("document.querySelector('.gltot').innerText.replace(/\\s+/g,' ')"),'| chip on',J("document.querySelectorAll('.glsec [data-glo].on').length"))
    pg.screenshot(path='/tmp/ks/g2_%s_edited.png'%tag)
    tap('[data-glgo]',1500);print('posted pieces',J(C+"('zb')"))
    # one lot with set price -> lot step
    go(pg,'#basket-at',2200);tap('[data-bkgo]',900);tap('[data-glm=lot]',600)
    if not pg.locator('#gllp').count():tap('[data-gllot]',600)
    print('lot step',J("[document.querySelector('#gll-h').innerText,document.querySelector('.glfv').innerText,[...document.querySelectorAll('.glpct button')].map(b=>b.innerText.replace(/\\n/g,' ')).join(' | ')]"))
    pg.screenshot(path='/tmp/ks/g2_%s_lotstep.png'%tag)
    tap('[data-glo="-0.1"]',400);tap('[data-glst="1"]',400);print('lot btn',J("document.querySelector('[data-gllotok]').innerText"),J("document.querySelector('.glrel').innerText"))
    tap('[data-gllotok]',600);print('back on sheet',J("document.querySelector('.gltot').innerText.replace(/\\s+/g,' ')"),'|',J("document.querySelector('[data-glgo]').innerText"))
    tap('[data-glgo]',1500);print('posted lot',J(C+"('at')"))
    # open to price or trade, pieces
    go(pg,'#basket-op',2200);tap('[data-bkgo]',900);tap('[data-glpr=open]',500)
    print('open sheet',J("[document.querySelector('.gltot').innerText.replace(/\\s+/g,' '),document.querySelectorAll('[data-glpi]').length,document.querySelector('[data-glgo]').innerText]"))
    pg.screenshot(path='/tmp/ks/g2_%s_open.png'%tag)
    tap('[data-glgo]',1500);print('posted open',J(C+"('op')"),'| bar',J("document.querySelector('.pfb .pfk').innerText.replace(/\\s+/g,' ')"))
    go(pg,'#g-snes-1887',3000);pg.wait_for_timeout(800)
    print('board shows',J("(()=>{const t=document.body.innerText;return [t.includes('Open to price or trade')||!!document.querySelector('.dpb .dpc.me'),t.includes('Open one')]})()"))
    pg.screenshot(path='/tmp/ks/g2_%s_board.png'%tag)
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
