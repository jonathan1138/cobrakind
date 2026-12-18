# Dec 18 mock: Top 100 on desktop. Variants: now; one column with podium and recommend bars; podium plus two columns
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
CSS=open('/home/claude/cobrakind/tools/mock/top100.css').read();JS=open('/home/claude/cobrakind/tools/mock/top100.js').read()
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,False,light,'');gfonts.use(pg);pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#games');pg.wait_for_timeout(3500)
        pg.evaluate("[...document.querySelectorAll('body>#app button,body>#app a')].find(b=>b.textContent.trim()==='Top 100').click()");pg.wait_for_timeout(2500)
        pg.evaluate("css=>{const s=document.createElement('style');s.textContent=css;document.head.appendChild(s)}",CSS);print(pg.evaluate(JS))
        y=pg.evaluate("(()=>{const e=document.querySelector('body>#app .mpmeta');return e.getBoundingClientRect().top+scrollY-90})()")
        for v in ['','one','two']:
            pg.evaluate("v=>{const a=document.querySelector('body>#app');if(v)a.dataset.mock=v;else delete a.dataset.mock}",v);pg.wait_for_timeout(300)
            pg.evaluate(f"scrollTo(0,{y})");pg.wait_for_timeout(500)
            pg.screenshot(path=f"/tmp/ks/top_{v or 'now'}_{'L' if light else 'D'}.png")
        print([e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
    b.close()
