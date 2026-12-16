# Header v3 mock: S1 seam, S2 tuck, S3 wash; desktop + phone light, phone dark; phone mid-pull
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
CSS=open('/home/claude/cobrakind/tools/mock/ghead3.css').read()
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph,light,vs in [(False,True,['1','2','3']),(True,True,['1','2','3']),(True,False,['2','3'])]:
        for v in vs:
            ctx,pg,errs=page(b,ph,light,'');gfonts.use(pg)
            if not ph:pg.set_viewport_size({'width':1280,'height':1000})
            pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3200);pg.add_style_tag(content=CSS)
            pg.evaluate("(v)=>{document.documentElement.classList.add('hs'+v);scrollTo(0,0);dispatchEvent(new Event('resize'))}",v);pg.wait_for_timeout(900)
            t=f'{"phone" if ph else "desk"}_{"light" if light else "dark"}_{v}';pg.screenshot(path=f'/tmp/ks/gh3_{t}.png')
            if ph:
                pg.mouse.wheel(0,220);pg.wait_for_timeout(1200);pg.screenshot(path=f'/tmp/ks/gh3_{t}_pull.png')
            ctx.close()
    b.close()
