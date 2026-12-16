# Dec 16: join sheet choices stand out (tint, coloured edge, side bar) in light and dark, want/sell and review
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg)
        pg.goto(BASE+'#g-nes-0');pg.wait_for_timeout(2500)
        pg.evaluate("openJoin({title:'Join the A Circus market',lead:'Post a want if you are looking for one, or place a sell if you have one.'})");pg.wait_for_timeout(500)
        r=pg.evaluate("[...document.querySelectorAll('.joinsheet .goopt')].map(e=>[getComputedStyle(e).backgroundColor,getComputedStyle(e).boxShadow.slice(0,40)])");print(light,r)
        if len(r)!=2 or r[0][0]==r[1][0]:F+=1
        pg.screenshot(path='/tmp/ks/jp_%s.png'%('l' if light else 'd'))
        pg.evaluate("document.querySelector('#intm').hidden=true;openJoin({title:'Review this',lead:'Tell people.',rt:1})");pg.wait_for_timeout(500)
        pg.screenshot(path='/tmp/ks/jpr_%s.png'%('l' if light else 'd'))
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
