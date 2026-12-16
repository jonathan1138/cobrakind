# Dec 16: light mode Level 2 "light strip" (option 4) on item page, home sample and market reviews; dark untouched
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
        tag=('p' if phone else 'd')+('l' if light else 'k')
        for h,n in [('g-snes-1887','item'),('welcome','home')]:
            pg.goto(BASE+('#'+h if h else ''));pg.wait_for_timeout(3500)
            r=pg.evaluate("(()=>{const d=document.querySelector('.hmbook');if(!d)return null;const b=getComputedStyle(d,'::before');return [b.height,b.backgroundImage.slice(0,40)]})()")
            print(tag,n,r)
            if r is None:F+=1
            elif light and abs(float(r[0][:-2])-120)>2:F+=1
            elif not light and 'radial' not in r[1]:F+=1
            pg.evaluate("const d=document.querySelector('.hmbook');d&&scrollTo(0,d.getBoundingClientRect().top+scrollY-80)");pg.wait_for_timeout(400)
            pg.screenshot(path=f'/tmp/ks/st_{tag}_{n}.png')
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
