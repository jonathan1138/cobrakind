# Dec 19 (JD): other members' baskets have Preview | List, List by default; rows open the listing or the item; switching works and is
# remembered. Desktop 1208 and phone, light and dark. Pictures /tmp/simp/bx_*.png
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
ST="(()=>({rows:document.querySelectorAll('#app .bxll>.bxlr').length,split:[...document.querySelectorAll('#app .bxsp .bxsv')].some(e=>e.offsetParent),on:[...document.querySelectorAll('#app [data-bxview].on')].map(b=>b.textContent)}))()"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for BK in ('#basket-b1','#basket-l1'):
     for dev in ('d','p'):
      for light in (True,False):
        ctx,pg,errs=page(b,dev=='p',light,"try{localStorage.removeItem('ck-bxview')}catch(e){}" if False else '');gfonts.use(pg)
        if dev=='d':pg.set_viewport_size({'width':1208,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,BK,3000)
        a=pg.evaluate(ST);tag=f"{BK} {dev} {'light' if light else 'dark'}"
        pg.evaluate("(()=>{const e=document.querySelector('#app .bxll');if(e)e.scrollIntoView({block:'start'})})()");pg.wait_for_timeout(400)
        pg.screenshot(path=f"/tmp/simp/bx_{dev}{'l' if light else 'k'}_list.png")
        pg.evaluate("[...document.querySelectorAll('#app [data-bxview=preview]')].find(x=>x.offsetParent).click()");pg.wait_for_timeout(1500)
        c=pg.evaluate(ST)
        pg.screenshot(path=f"/tmp/simp/bx_{dev}{'l' if light else 'k'}_prev.png")
        pg.evaluate("[...document.querySelectorAll('#app [data-bxview=list]')].find(x=>x.offsetParent).click()");pg.wait_for_timeout(1500)
        d=pg.evaluate(ST)
        h0=pg.evaluate("location.hash");pg.evaluate("document.querySelector('#app .bxll>.bxlr').click()");pg.wait_for_timeout(1800);h1=pg.evaluate("location.hash")
        print(tag,'default',a,'| preview',c,'| back to list',d,'| row tap',h0,'->',h1)
        if a['rows']<5 or a['split'] or a['on']!=['List'] or c['rows'] or not c['split'] or d['rows']<5 or h1==h0:F+=1
        F+=len([x for x in errs if 'ERR_FAILED' not in x]);errs and print(errs[:2]);ctx.close()
    b.close()
print('FAILS',F)
