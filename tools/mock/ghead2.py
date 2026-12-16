# Item header mock (Dec 15): A/B, desktop light/dark, phone light/dark
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
CSS=open('/home/claude/cobrakind/tools/mock/ghead2.css').read()
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph,light,vs in [(False,True,['now','1','2']),(False,False,['1']),(True,True,['now','1','2']),(True,False,['1'])]:
        ctx,pg,errs=page(b,ph,light,'');gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1280,'height':1000})
        pg.goto(BASE+'#ps5-a-bird-story' if False else BASE+'#g-snes-1887');pg.wait_for_timeout(3500);pg.add_style_tag(content=CSS)
        for v in vs:
            pg.evaluate("(v)=>{document.documentElement.classList.remove('hf1','hf2');if(v!=='now')document.documentElement.classList.add('hf'+v);scrollTo(0,0);dispatchEvent(new Event('resize'))}",v);pg.wait_for_timeout(900)
            t=f'{"phone" if ph else "desk"}_{"light" if light else "dark"}_{v}';pg.screenshot(path=f'/tmp/ks/gh2_{t}.png')
        print(ph,light,[e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    b.close()
