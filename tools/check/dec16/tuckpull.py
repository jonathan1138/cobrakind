# Dec 16: pulling the board up on a phone, the tucked header card stays put with its contents (no white card riding up)
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg)
        pg.goto(BASE+'#g-sms-1');pg.wait_for_timeout(300);pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3200)
        J="(()=>{const g=document.querySelector('.ghead'),c=g.querySelector('.gi');return [Math.round(g.getBoundingClientRect().top),Math.round(c.getBoundingClientRect().top),g.classList.contains('lfx')]})()"
        a=pg.evaluate(J)
        for y in [60,140,220]:
            pg.evaluate(f"scrollTo(0,{y})");pg.wait_for_timeout(350);r=pg.evaluate(J)
            d=(r[1]-r[0])-(a[1]-a[0]);print('light' if light else 'dark',y,r,'gap change',d)
            if abs(d)>2:F+=1
            if y==140:pg.screenshot(path=f'/tmp/ks/tuckpull_{"l" if light else "d"}.png')
        ctx.close()
    b.close()
print('FAILS',F)
