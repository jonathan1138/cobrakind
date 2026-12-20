"""(Dec 19 late: Cancel this basket now deletes it.) Staged / Live: a basket goes live through the review sheet (each piece, or one lot when it's all one market),
   pulls back in one tap, an item can be live in one place at a time; Baskets tab sections; Featured lots and the Lots tab on a console page, the market page Lots tab, In N lots on an item page.
   python3 tools/check/baskets/stage_live.py [light] [desktop]   (screenshots to /tmp/ks/sl_*.png)"""
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;PH='desktop' not in sys.argv;tag=('l' if LT else 'k')+('p' if PH else 'd')
mk=lambda i,n,v,rs,side='have',extra={}:{'id':i,'name':n,'desc':'','side':side,'vis':v,'created':1,'items':[{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1+k} for k,r in enumerate(rs)],**extra}
A=['g:atari2600:%d'%k for k in (7,25,62,93,123,178)]
colls=[mk('mystuff','All my stuff','private',A+['g:snes:1674','g:nes:334'],extra={'all':1}),mk('attic','Attic carts','private',A),mk('mixed','Garage finds','private',['g:snes:1674','g:nes:334','g:atari2600:7']),mk('hunt','Still hunting','private',['g:snes:1561','g:snes:394'],side='want')]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
out=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,PH,LT,INIT)
    def tap(sel,wait=700):
        el=pg.locator(sel).first;el.scroll_into_view_if_needed();(el.tap() if PH else el.click());pg.wait_for_timeout(wait)
    J=lambda e:pg.evaluate(e)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    go(pg,'#baskets',2500);pg.screenshot(path='/tmp/ks/sl_%s_tab.png'%tag)
    print('tab',J("[document.querySelector('.bkall2')&&document.querySelector('.bkall2').innerText.replace(/\\s+/g,' '),[...document.querySelectorAll('.bkmh2 h2')].map(h=>h.innerText).join('|'),[...document.querySelectorAll('.bkr2')].map(r=>r.innerText.replace(/\\s+/g,' ')).join(' / ')]"))
    go(pg,'#coll-attic',2200);pg.screenshot(path='/tmp/ks/sl_%s_staged.png'%tag)
    print('bar',J("document.querySelector('.pfb .pfk').innerText.replace(/\\s+/g,' ')"))
    tap('[data-bkgo]',800);pg.screenshot(path='/tmp/ks/sl_%s_sheet.png'%tag)
    print('sheet',J("[document.querySelector('[data-glm].on').dataset.glm,document.querySelector('#glname')&&document.querySelector('#glname').value,document.querySelector('[data-glgo]').innerText,document.querySelectorAll('.glr').length]"))
    tap('[data-glm=pieces]',500);print('pieces btn',J("document.querySelector('[data-glgo]').innerText"))
    tap('[data-glm=lot]',500)
    if not pg.locator('#gllp').count():tap('[data-gllot]',500)
    pg.screenshot(path='/tmp/ks/sl_%s_lotprice.png'%tag);tap('[data-glo="-0.1"]',400);tap('[data-gllotok]',500);print('lot 10% btn',J("document.querySelector('[data-glgo]').innerText"))
    tap('[data-glgo]',1800);pg.screenshot(path='/tmp/ks/sl_%s_live.png'%tag)
    print('live bar',J("document.querySelector('.pfb .pfk').innerText.replace(/\\s+/g,' ')"),J("(()=>{const c=JSON.parse(localStorage.getItem('ck-colls')).find(c=>c.id==='attic');return [c.vis,c.sale.mode,c.sale.ask,c.sale.lotName]})()"))
    # the lot in the Atari market
    go(pg,'#p-atari2600',2800);pg.screenshot(path='/tmp/ks/sl_%s_market.png'%tag)
    print('featured',J("[...document.querySelectorAll('.lotrow .lott')].map(x=>x.innerText).join(' | ')"))
    tap('[data-tab=lots]',1800);pg.screenshot(path='/tmp/ks/sl_%s_lots.png'%tag);print('lots tab',J("location.hash"),J("document.querySelectorAll('.lotgrid .lotc').length"))
    go(pg,'#games',2800);tap('[data-mpt=lots]',1500);pg.screenshot(path='/tmp/ks/sl_%s_mplots.png'%tag);print('market page lots',J("[...document.querySelectorAll('[data-mpls]')].map(b=>b.innerText).join('|')"),J("[...document.querySelectorAll('.lotr .lott')].map(x=>x.innerText).join(' | ')"))
    go(pg,'#g-atari2600-7',2800);print('item lots',J("[(document.querySelector('.lvlots')||{}).innerText,document.querySelectorAll('#ilots .lotc').length]"))
    # mixed basket: one lot not allowed; item already live elsewhere blocks until pulled back
    go(pg,'#coll-mixed',2200);tap('[data-bkgo]',800);pg.screenshot(path='/tmp/ks/sl_%s_mixed.png'%tag)
    print('mixed',J("[document.querySelector('[data-glm=lot]').disabled,document.querySelector('[data-glm].on').dataset.glm,!!document.querySelector('.glwarn'),document.querySelector('[data-glgo]').disabled]"))
    tap('[data-glpb]',800);print('after pull other',J("[!!document.querySelector('.glwarn'),document.querySelector('[data-glgo]').disabled,document.querySelector('[data-glgo]').innerText]"))
    tap('[data-glgo]',1800);print('mixed live',J("document.querySelector('.pfb .pfk').innerText.replace(/\\s+/g,' ')"))
    tap('[data-bkpull]',700);pg.screenshot(path='/tmp/ks/sl_%s_pull.png'%tag);print('pull ask',J("document.querySelector('#ckask').innerText.replace(/\\s+/g,' ')"))
    # (Dec 19 late) cancelling a basket deletes it and takes its listings down
    pg.locator('#ckask button',has_text='Cancel basket').click();pg.wait_for_timeout(1500)
    print('pulled',J("location.hash"),J("JSON.parse(localStorage.getItem('ck-colls')).some(c=>c.id==='mixed')"))
    # wish list from the Baskets tab
    go(pg,'#coll-hunt',2200);tap('[data-bkgo]',800);print('want sheet',J("[document.querySelector('#gl-h').innerText,document.querySelector('[data-glgo]').innerText]"));tap('[data-glgo]',1800)
    go(pg,'#baskets',2200);print('tab after',J("[...document.querySelectorAll('.bkr2')].map(r=>r.innerText.replace(/\\s+/g,' ')).join(' / ')"));pg.screenshot(path='/tmp/ks/sl_%s_tab2.png'%tag)
    go(pg,'#coll-mystuff',2000);print('all bar',J("document.querySelector('.pfb .pfk').innerText.replace(/\\s+/g,' ')"))
    print('errs',[e for e in errs if 'ERR_FAILED' not in e][:3])
