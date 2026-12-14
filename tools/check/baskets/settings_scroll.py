"""Basket settings card (JD, Dec 14): with settings open the page scrolls plainly (no pinned sheet over the card, band not
   raised above the header); closed again, the holdings sheet docks. Prints positions; screenshots /tmp/ks/ps_*.png. Args: [light]"""
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
light='light' in sys.argv
R=['g:atari2600:7','g:nes:334','pm:762','g:snes:1674','g:atari2600:25','g:atari2600:63','g:atari2600:94','g:nes:1385','g:nes:526']
init="""try{localStorage.setItem('ck-colls',JSON.stringify([{id:'mystuff',all:1,name:'All my stuff',side:'have',vis:'private',items:%s,created:Date.now()-9e8}]))}catch(e){}"""%str([{'ref':r} for r in R]).replace("'",'"')
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
  ctx,pg,errs=page(b,True,light,init)
  pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(2500)
  pg.click('[data-pfset]');pg.wait_for_timeout(800)
  M="()=>{const s=document.querySelector('#pfset'),h=document.querySelector('.pfh');const r=e=>e?[Math.round(e.getBoundingClientRect().top),Math.round(e.getBoundingClientRect().bottom)]:null;return {set:r(s),sheet:r(h),sy:Math.round(scrollY),max:document.documentElement.scrollHeight-innerHeight,cut:h&&h.style.getPropertyValue('--mpcut'),pin:h&&h.className}}"
  print('open',pg.evaluate(M));pg.screenshot(path='/tmp/ks/ps1.png')
  for y in (300,600,2000):
    pg.evaluate(f"scrollTo(0,{y})");pg.wait_for_timeout(600);print(y,pg.evaluate(M));pg.screenshot(path=f'/tmp/ks/ps_{y}.png')
  pg.evaluate("scrollTo(0,0)");pg.wait_for_timeout(400);pg.click('[data-pfsetx]');pg.wait_for_timeout(600)
  pg.evaluate("scrollTo(0,5000)");pg.wait_for_timeout(800);print('closed, docked',pg.evaluate(M));pg.screenshot(path='/tmp/ks/ps_closed.png')
  print([e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close();b.close()
