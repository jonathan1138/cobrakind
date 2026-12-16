# Market panel mock (Dec 15): variants A/B/C, desktop light + dark, phone light
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
CSS=open('/home/claude/cobrakind/tools/mock/mpband.css').read()
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph,light,vs in [(False,True,['now','A','B','C']),(False,False,['A','B','C']),(True,True,['B','C']),(True,False,['B'])]:
        ctx,pg,errs=page(b,ph,light,'');gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#games');pg.wait_for_timeout(3500);pg.add_style_tag(content=CSS)
        for v in vs:
            pg.evaluate("(v)=>{document.documentElement.classList.remove('mkA','mkB','mkC');if(v!=='now')document.documentElement.classList.add('mk'+v)}",v)
            pg.evaluate("document.querySelector('#band').scrollIntoView({block:'start'});scrollBy(0,-%d)"%(110 if ph else 120));pg.wait_for_timeout(700)
            t=f'{"phone" if ph else "desk"}_{"light" if light else "dark"}_{v}';pg.screenshot(path=f'/tmp/ks/mpb_{t}.png')
        print(ph,light,[e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    b.close()
