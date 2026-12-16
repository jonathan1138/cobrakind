# Dec 16: light-mode item header wash + figures band (4 + 5); dark untouched; phone + desktop
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in [True,False]:
     for light in [True,False]:
        ctx,pg,errs=page(b,phone,light,'');gfonts.use(pg)
        pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3500);pg.evaluate("scrollTo(0,0)");pg.wait_for_timeout(600)
        r=pg.evaluate("(()=>{const g=document.querySelector('.ghead'),f=g.querySelector('.figs');return [getComputedStyle(g).backgroundImage.slice(0,30),getComputedStyle(f).backgroundImage.slice(0,30)]})()")
        tag=('p' if phone else 'd')+('l' if light else 'k');print(tag,r)
        if light and ('radial' not in r[0] or 'linear' not in r[1]):F+=1
        if not light and r!=['none','none']:F+=1
        pg.screenshot(path=f'/tmp/ks/ht_{tag}.png')
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
