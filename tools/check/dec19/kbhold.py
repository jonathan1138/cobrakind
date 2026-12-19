# Dec 19: focusing a price field in a pop-up and shrinking the view (as the iPhone keyboard does) keeps --ckvh and the pinned
# card behind as they were, the sheet keeps its contents; leaving the field re-measures
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
import json
R=['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','g:nes:100','pm:1','g:snes:239','g:snes:1561','g:snes:394','g:nes:200','g:nes:300','g:nes:400']
colls=[{'id':'shelf','name':'SNES shelf','desc':'','side':'have','vis':'private','created':1,'items':[{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1+k} for k,r in enumerate(R)]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
F=0
ST="""(()=>{const R=document.documentElement.style.getPropertyValue('--ckvh');const sh=document.querySelector('#intm .sheet');const pin=document.querySelector('.mppin');const a=document.activeElement;
return {ckvh:R,sheet:sh?Math.round(sh.getBoundingClientRect().height):0,sheetCls:sh?sh.className:'',pin:pin?Math.round(pin.getBoundingClientRect().height):0,focus:a?a.tagName+'.'+a.className:''}})()"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,True,light,INIT);gfonts.use(pg)
        pg.goto(BASE+'#home');pg.wait_for_timeout(1500);pg.evaluate("location.hash='#coll-shelf'");pg.wait_for_timeout(3000)
        pg.evaluate("window.scrollTo(0,400)");pg.wait_for_timeout(800)
        n=pg.evaluate("document.querySelectorAll('[data-pfpaid]').length")
        print('hash',pg.evaluate('location.hash'),'paid buttons',n)
        pg.evaluate("document.querySelector('[data-pfpaid]').click()");pg.wait_for_timeout(1200)
        a=pg.evaluate(ST)
        inp=pg.query_selector('#intm .sheet input')
        inp.focus();pg.wait_for_timeout(500)
        pg.set_viewport_size({'width':390,'height':480});pg.wait_for_timeout(800)
        c=pg.evaluate(ST)
        pg.screenshot(path=f"/tmp/ks/kb_{'L' if light else 'D'}.png")
        pg.evaluate("document.activeElement.blur()");pg.wait_for_timeout(800)
        d=pg.evaluate(ST)
        ok=a['sheet']>150 and c['ckvh']==a['ckvh'] and c['pin']==a['pin'] and c['sheet']>150 and d['ckvh']=='480px'
        F+=0 if ok else 1
        print('light' if light else 'dark','\n open ',a,'\n typing',c,'\n after',d,'\n','OK' if ok else 'FAIL',[e for e in errs if 'ERR_FAILED' not in e][:3])
        ctx.close()
    b.close()
print('FAILS',F)
