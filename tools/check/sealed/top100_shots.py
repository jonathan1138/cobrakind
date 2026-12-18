import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,light,mk in [(1280,False,'games'),(1280,True,'games'),(1000,False,'pinball'),(1440,False,'pokemon'),(420,False,'games')]:
        ctx,pg,errs=page(b,w<700,light,'');gfonts.use(pg)
        if w>700:pg.set_viewport_size({'width':w,'height':900})
        pg.goto(BASE+'#'+mk);pg.wait_for_timeout(3500)
        pg.evaluate("[...document.querySelectorAll('body>#app button,body>#app a')].find(b=>b.textContent.trim()==='Top 100').click()");pg.wait_for_timeout(2500)
        y=pg.evaluate("(()=>{const e=document.querySelector('body>#app .mpmeta');return e?e.getBoundingClientRect().top+scrollY-90:0})()")
        pg.evaluate(f"scrollTo(0,{y})");pg.wait_for_timeout(800)
        pg.screenshot(path=f"/tmp/shots/t100_{mk}_{w}{'L' if light else 'D'}.png")
        # scroll to bottom to load all rows
        if w>700:
            for k in range(8):pg.evaluate("scrollBy(0,2500)");pg.wait_for_timeout(400)
            print(mk,w,'rows',pg.evaluate("document.querySelectorAll('body>#app .mkr').length"),'pod',pg.evaluate("document.querySelectorAll('body>#app .mkpc').length"))
        else:print('phone mptr',pg.evaluate("document.querySelectorAll('body>#app .mptr').length"),pg.evaluate("document.querySelectorAll('body>#app .mkpc').length"))
        print([e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
