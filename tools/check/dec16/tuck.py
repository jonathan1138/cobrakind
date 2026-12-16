# Dec 16: item header tucked under the board; overlap, corners; phone + desk, light + dark; market and reviews mode
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in [True,False]:
     for light in [True,False]:
      for h in ['g-snes-1887','g-snes-1887-reviews','pm-1']:
        T=('phone' if ph else 'desk')+('_light' if light else '_dark')+'_'+h
        ctx,pg,errs=page(b,ph,light,'');gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1280,'height':1000})
        pg.goto(BASE+'#'+h);pg.wait_for_timeout(3200);pg.evaluate('scrollTo(0,0)');pg.wait_for_timeout(700)
        r=pg.evaluate("(()=>{const g=document.querySelector('.ghead'),k=document.querySelector('.book.gbk');if(!g||!k)return null;const a=g.getBoundingClientRect(),c=k.getBoundingClientRect();return {over:Math.round(a.bottom-c.top),dl:Math.round(c.left-a.left),dr:Math.round(a.right-c.right),rad:getComputedStyle(g).borderTopLeftRadius,bg:getComputedStyle(g).backgroundColor}})()")
        print(T,r)
        if not r or r['over']<10 or abs(r['dl'])>1 or abs(r['dr'])>1:F+=1
        pg.screenshot(path=f'/tmp/ks/tuck_{T}.png')
        E=[e for e in errs if 'ERR_FAILED' not in e];F+=len(E)
        if E:print(' errs',E)
        ctx.close()
    b.close()
print('FAILS',F)
