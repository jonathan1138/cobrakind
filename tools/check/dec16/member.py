# Dec 16: member page stat tiles and lists on white; phone light L2 marigold toned down
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg)
        pg.goto(BASE+'#u-mike-r');pg.wait_for_timeout(2500)
        r=pg.evaluate("['.mstats>div','.mlist'].map(s=>{const e=document.querySelector('.mpage '+s);return e?getComputedStyle(e).backgroundColor:null})");print(light,r)
        if None in r or len(set(r))!=1:F+=1
        pg.evaluate("document.querySelector('.mstats').scrollIntoView({block:'start'});scrollBy(0,-80)");pg.wait_for_timeout(300)
        pg.screenshot(path='/tmp/ks/mem_%s.png'%('l' if light else 'd'))
        for t in ['tx','rv']:
            x=pg.evaluate("(()=>{const b=[...document.querySelectorAll('[data-mt]')];return b.map(x=>x.dataset.mt)})()")
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
