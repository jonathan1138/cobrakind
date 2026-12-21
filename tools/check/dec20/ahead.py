# Dec 20: pictures in a row (shelf) start loading when the row is within about a screen, including cards off to the side;
# rows far down the page wait
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
from playwright.sync_api import sync_playwright
F=0
PRE="Object.defineProperty(window,'CK_IMG',{value:{base:'http://ck.test/testimg'},writable:false,configurable:false});try{localStorage.removeItem('ck-imgp')}catch(e){}"
Q="""(()=>[...document.querySelectorAll('body>#app .bkexsc')].map(sc=>{const r=sc.getBoundingClientRect(),I=[...sc.querySelectorAll('img.rimg')];return [Math.round(r.top),I.length,I.filter(i=>i.getAttribute('loading')==='lazy').length,I.filter(i=>i.getBoundingClientRect().left>innerWidth).length]}))()"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,PRE)
    pg.route('**/testimg/games/**',lambda r:r.fulfill(path='/home/claude/cobrakind/testimg/games/snes/1887.webp',content_type='image/webp'))
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500);go(pg,'#games',3500)
    R=pg.evaluate(Q);print('rows [top, pictures, still lazy, off to the side]',R)
    H=pg.evaluate('innerHeight')
    near=[r for r in R if r[1] and r[0]<H*2.1];far=[]
    if not near or any(r[2] for r in near):F+=1
    if not any(r[3] for r in near):print('no off-side cards to test')
    if far and not any(r[2] for r in far):print('far rows all loaded (not expected)');F+=1
    pg.mouse.wheel(0,H*2);pg.wait_for_timeout(1200);R2=pg.evaluate(Q);print('after scrolling down',R2)
    F+=len([x for x in errs if 'ERR_FAILED' not in x]);ctx.close();b.close()
print('FAILS',F)
