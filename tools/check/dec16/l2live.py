# Level 2 in the home card's style (Dec 15/16): phone + desktop, light + dark; rows tap through; show-all; animation once
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
ITEM=sys.argv[1] if len(sys.argv)>1 else 'g-snes-1887'
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in [True,False]:
        for light in [True,False]:
            ctx,pg,errs=page(b,ph,light,'');gfonts.use(pg);t=f'{"phone" if ph else "desk"}_{"light" if light else "dark"}'
            if not ph:pg.set_viewport_size({'width':1280,'height':980})
            pg.goto(BASE+'#'+ITEM);pg.wait_for_timeout(3500)
            info=pg.evaluate("""(()=>{const c=document.querySelector('.dpb');if(!c)return null;const r=c.getBoundingClientRect();
              return {w:Math.round(r.width),rows:c.querySelectorAll('.hmr').length,vis:[...c.querySelectorAll('.hmr')].filter(x=>x.offsetHeight).length,
              still:c.classList.contains('still'),pills:c.querySelectorAll('.dpact>*').length,lvls:!!document.querySelector('.book.dpon>.lvls')&&document.querySelector('.book.dpon>.lvls').offsetHeight,
              over:[...c.querySelectorAll('.dpc')].filter(e=>e.scrollWidth>e.clientWidth+1).length}})()""")
            print(t,info)
            if not info or info['lvls'] or info['over']:F+=1
            pg.evaluate("document.querySelector('.dpb').scrollIntoView({block:'start'});scrollBy(0,-%d)"%(62 if ph else 80));pg.wait_for_timeout(2400)
            pg.screenshot(path=f'/tmp/ks/l2live_{t}.png')
            if ph and not light:
                pg.goto(BASE+'#markets');pg.wait_for_timeout(800);pg.goto(BASE+'#'+ITEM);pg.wait_for_timeout(2500)
                st=pg.evaluate("document.querySelector('.dpb').classList.contains('still')");print('second visit still',st);F+=not st
                h0=pg.evaluate("location.hash");pg.evaluate("document.querySelector('.dpb [data-dpk^=r]').click()");pg.wait_for_timeout(1500)
                h1=pg.evaluate("location.hash");print('tap seller',h0,'->',h1,pg.evaluate("!!document.querySelector('#l2m:not([hidden]),.dsheet,.sheet')"))
            E=[e for e in errs if 'ERR_FAILED' not in e];print(' errs',E);F+=len(E)
            ctx.close()
    b.close()
print('FAILS',F)
