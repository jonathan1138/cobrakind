# Renders the Level 2 mock (JD, Dec 15) on the real item page: phone and desktop, light and dark, plus the current board.
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
JS=open('/home/claude/cobrakind/tools/mock/l2depth.js').read();CSS=open('/home/claude/cobrakind/tools/mock/l2depth.css').read()
ITEM=sys.argv[1] if len(sys.argv)>1 else 'g-snes-1887'
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in [True,False]:
        for light in [True,False]:
            ctx,pg,errs=page(b,ph,light,'');gfonts.use(pg);t=f'{"phone" if ph else "desk"}_{"light" if light else "dark"}'
            if not ph:pg.set_viewport_size({'width':1280,'height':980})
            pg.goto(BASE+'#'+ITEM);pg.wait_for_timeout(3500)
            # the current board, for comparison
            if ph:pg.evaluate("scrollTo(0,0)");
            pg.evaluate("document.querySelector('.book').scrollIntoView({block:'start'});scrollBy(0,-%d)"%(70 if ph else 90));pg.wait_for_timeout(900)
            pg.screenshot(path=f'/tmp/ks/l2mock_now_{t}.png')
            pg.add_style_tag(content=CSS);pg.evaluate(JS);ok=pg.evaluate("window.ckMockL2&&ckMockL2()");pg.wait_for_timeout(2600)
            pg.evaluate("document.querySelector('.dpb').scrollIntoView({block:'start'});scrollBy(0,-%d)"%(62 if ph else 80));pg.wait_for_timeout(900)
            pg.screenshot(path=f'/tmp/ks/l2mock_{t}.png')
            print(t,ok,[e for e in errs if 'ERR_FAILED' not in e])
            ctx.close()
    b.close()
