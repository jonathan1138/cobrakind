# Dec 16: the board card is the sheet (no grey frame, grip inside, corners line up); Last price cell back to normal
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
J="""(()=>{const bk=document.querySelector('.book.dpon'),c=bk.querySelector('.dpb'),g=bk.querySelector(':scope>.bkgrip'),s=getComputedStyle(bk),r=e=>e.getBoundingClientRect();
 const lp=document.querySelector('.figs .lpx,.lpx');const ls=lp?getComputedStyle(lp):null;
 return {bookBg:s.backgroundColor,bookSh:s.boxShadow,dy:Math.round(r(c).top-r(bk).top),gripIn:g&&g.offsetHeight?(r(g).top>=r(c).top-.5&&r(g).bottom<=r(c).top+30):null,lpBg:ls&&ls.backgroundColor,lpDisp:ls&&ls.display}})()"""
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in [True,False]:
     for light in [True,False]:
      for h in ['g-snes-1887','g-snes-1887-reviews']:
        T=('phone' if ph else 'desk')+'_'+('light' if light else 'dark')+('_rv' if 'rev' in h else '')
        ctx,pg,errs=page(b,ph,light,'');gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1400,'height':900})
        pg.goto(BASE+'#'+h);pg.wait_for_timeout(3200)
        r=pg.evaluate(J);print(T,r)
        if r['bookBg'] not in('rgba(0, 0, 0, 0)','transparent') or r['bookSh']!='none' or r['dy']!=0 or r['gripIn'] is False:F+=1
        if r['lpBg'] not in (None,'rgba(0, 0, 0, 0)'):F+=1
        pg.evaluate("document.querySelector('.book.dpon').scrollIntoView({block:'start'});scrollBy(0,-%d)"%(300 if ph else 260));pg.wait_for_timeout(2200)
        pg.screenshot(path=f'/tmp/ks/frame_{T}.png')
        E=[e for e in errs if 'ERR_FAILED' not in e];F+=len(E)
        ctx.close()
    b.close()
print('FAILS',F)
