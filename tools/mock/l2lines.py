import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
CSS=open('/home/claude/cobrakind/tools/mock/l2lines.css').read()
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg)
        pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3200);pg.add_style_tag(content=CSS)
        for v in ['none','M','MTB']:
            pg.evaluate("(v)=>{document.documentElement.classList.remove('lnM','lnMTB');if(v!=='none')document.documentElement.classList.add('ln'+v);document.querySelector('.dpb').scrollIntoView({block:'start'});scrollBy(0,-60)}",v);pg.wait_for_timeout(900)
            pg.screenshot(path=f'/tmp/ks/ln_{"l" if light else "d"}_{v}.png')
        ctx.close()
    b.close()
