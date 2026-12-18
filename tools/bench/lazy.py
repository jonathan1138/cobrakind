import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
Q="""(()=>{const P=document.querySelector('#band .mppanel'),pr=P.getBoundingClientRect();return [...document.querySelectorAll('#band .mprec .bkexsc')].map(sc=>{const r=sc.getBoundingClientRect();const vis=r.bottom>pr.top&&r.top<pr.bottom;return (vis?'V':'-')+sc.querySelectorAll('.mpartf').length+'/'+sc.querySelectorAll('.mpartl').length}).join(' ')})()"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,'');gfonts.use(pg);pg.set_viewport_size({'width':420,'height':912})
    pg.goto(BASE+'#games');pg.wait_for_timeout(5000)
    pg.evaluate("document.querySelector('#band .mptabs').scrollIntoView()");pg.wait_for_timeout(1500)
    print('start',pg.evaluate(Q))
    pg.evaluate("document.querySelector('#band .mppanel').scrollBy(0,1400)");pg.wait_for_timeout(1200)
    print('scrolled',pg.evaluate(Q))
    pg.evaluate("[...document.querySelectorAll('#band .mprec .bkexsc')].forEach(sc=>{const P=document.querySelector('#band .mppanel').getBoundingClientRect(),r=sc.getBoundingClientRect();if(r.bottom>P.top&&r.top<P.bottom)sc.scrollLeft=900})");pg.wait_for_timeout(1200)
    print('swiped',pg.evaluate(Q))
    pg.screenshot(path='/tmp/sh/lazy.png');print(errs[:3])
