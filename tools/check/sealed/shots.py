import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
OUT='/tmp/sh/pks/';import os;os.makedirs(OUT,exist_ok=True)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in [True,False]:
     for light in [False,True]:
        T=('p' if ph else 'd')+('L' if light else 'D')
        ctx,pg,errs=page(b,ph,light,'');gfonts.use(pg)
        if ph:pg.set_viewport_size({'width':420,'height':912})
        def go(h,w=3500):pg.goto(BASE+h);pg.wait_for_timeout(w)
        go('#pokemon');pg.screenshot(path=OUT+T+'_home.png')
        pg.evaluate("document.querySelector('[data-xs=\"pokemon:box\"]').click()");pg.wait_for_timeout(400);pg.screenshot(path=OUT+T+'_homebox.png',clip={'x':0,'y':0,'width':420 if ph else 1280,'height':460})
        go('#pokemon-sealed');pg.screenshot(path=OUT+T+'_sealed.png')
        go('#pkmn-set-me55');pg.screenshot(path=OUT+T+'_set.png')
        pg.evaluate("document.querySelector('[data-pkt=sealed]').click()");pg.wait_for_timeout(600);pg.evaluate("document.querySelector('.pktabs').scrollIntoView({block:'start'});scrollBy(0,-70)");pg.wait_for_timeout(300);pg.screenshot(path=OUT+T+'_setsealed.png')
        pg.evaluate("document.querySelector('[data-pkt=cs]').click()");pg.wait_for_timeout(600);pg.screenshot(path=OUT+T+'_setcs.png')
        go('#pkse-704190');pg.screenshot(path=OUT+T+'_item.png')
        pg.evaluate("document.querySelector('[data-pkin]').click()");pg.wait_for_timeout(700);pg.screenshot(path=OUT+T+'_inside.png')
        go('#pkse-set-me55');pg.screenshot(path=OUT+T+'_csitem.png')
        print(T,[e for e in errs if 'ERR_FAILED' not in e][:5])
        ctx.close()
    b.close()
