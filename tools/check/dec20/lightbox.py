# Dec 20: tapping the item page's picture opens it in the photo viewer at its own shape (real picture or drawing);
# double-tap zooms; swipe down closes; swiping back from the page still works
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
PRE="Object.defineProperty(window,'CK_IMG',{value:{base:'http://ck.test/testimg'},writable:false,configurable:false});try{localStorage.removeItem('ck-imgp')}catch(e){}"
Q="(()=>{const z=document.querySelector('.zbox');if(!z)return null;const i=document.querySelector('#zin'),r=i.getBoundingClientRect(),c=i.querySelector('.zraw>img,.zraw>svg');return {w:Math.round(r.width),h:Math.round(r.height),kind:c&&c.tagName,cap:document.querySelector('#zcap').textContent}})()"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in [True,False]:
     for light in [False,True]:
      for real in [True,False]:
        ctx,pg,errs=page(b,phone,light,PRE if real else '');gfonts.use(pg)
        pg.goto(BASE+'#home');pg.wait_for_timeout(1200);go(pg,'#g-snes-1887',3500)
        h=pg.evaluate("(()=>{const h=document.querySelector('body>#app .ghead>.hasdrw');const r=h.getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+r.height/2,ok:h.classList.contains('rok')}})()")
        if phone: pg.touchscreen.tap(h['x'],h['y'])
        else: pg.mouse.click(h['x'],h['y'])
        pg.wait_for_timeout(500);o=pg.evaluate(Q)
        tag=f"{'phone' if phone else 'desk'}_{'light' if light else 'dark'}_{'real' if real else 'drawn'}"
        print(tag,'loaded' if h['ok'] else 'drawing',o)
        if not o or o['kind']!=('IMG' if real else 'svg'):F+=1
        pg.screenshot(path=f'/tmp/ks/lb_{tag}.png')
        if phone and o:
            cdp=ctx.new_cdp_session(pg);T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
            # double tap zoom
            for _ in range(2):T('touchStart',[{'x':195,'y':420}]);T('touchEnd',[]);pg.wait_for_timeout(120)
            pg.wait_for_timeout(300);z=pg.evaluate("document.querySelector('#zlv').textContent");print(' zoom',z)
            if z=='100%':F+=1
            for _ in range(2):T('touchStart',[{'x':195,'y':420}]);T('touchEnd',[]);pg.wait_for_timeout(120)
            pg.wait_for_timeout(500)
            T('touchStart',[{'x':195,'y':300}])
            for i in range(1,12):T('touchMove',[{'x':195,'y':300+i*20}]);pg.wait_for_timeout(16)
            T('touchEnd',[]);pg.wait_for_timeout(600)
            g=pg.evaluate("!!document.querySelector('.zbox')");print(' open after swipe down',g)
            if g:F+=1
            # swipe back from the page still works
            T('touchStart',[{'x':6,'y':420}])
            for i in range(1,14):T('touchMove',[{'x':6+i*16,'y':420}]);pg.wait_for_timeout(16)
            T('touchEnd',[]);pg.wait_for_timeout(1500);hh=pg.evaluate('location.hash');print(' after swipe back',hh)
            if hh=='#g-snes-1887':F+=1
        F+=len([x for x in errs if 'ERR_FAILED' not in x]);ctx.close()
    b.close()
print('FAILS',F)
