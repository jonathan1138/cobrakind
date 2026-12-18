import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (True,False):
        ctx,pg,errs=page(b,False,light,'');gfonts.use(pg);pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#games');pg.wait_for_timeout(3500)
        pg.evaluate("[...document.querySelectorAll('#band .mptabs .pill')].find(b=>b.textContent.trim()==='Top 100').click()");pg.wait_for_timeout(2500)
        y=pg.evaluate("(()=>{const e=document.querySelector('body>#app .mpmeta');return e.getBoundingClientRect().top+scrollY-90})()");pg.evaluate(f"scrollTo(0,{y})");pg.wait_for_timeout(600)
        pg.screenshot(path=f"/tmp/shots/c_wide_{light}.png")
        if light:
            pg.set_viewport_size({'width':1900,'height':900});pg.wait_for_timeout(800);pg.evaluate(f"scrollTo(0,{y})");pg.wait_for_timeout(500);pg.screenshot(path="/tmp/shots/c_1900.png")
            pg.set_viewport_size({'width':700,'height':900});pg.wait_for_timeout(4000)
            print('meta',pg.evaluate("document.querySelectorAll('body>#app .mpmeta').length"),'hlist',pg.evaluate("document.querySelectorAll('body>#app #band .hlist .mptrb').length"));print('narrowed: pod',pg.evaluate("document.querySelectorAll('body>#app .mkpc').length"),'phone rows',pg.evaluate("document.querySelectorAll('body>#app .mptrb').length"),pg.evaluate("location.hash"))
            pg.set_viewport_size({'width':1280,'height':900});pg.wait_for_timeout(4000)
            print('widened: pod',pg.evaluate("document.querySelectorAll('body>#app .mkpc').length"),'phone rows',pg.evaluate("document.querySelectorAll('body>#app .mptrb').length"))
        print([e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
