"""Dialogs and overlays in four modes: python3 dialogs.py OUT"""
import sys,os,io
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image
OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True)
D=[('ask','#basket-lt',"[...document.querySelectorAll('button')].find(b=>/Cancel lot/.test(b.textContent)).click()"),
   ('paid','#coll-mystuff',"[...document.querySelectorAll('.pfr [data-pfpaid]')][1].click()"),
   ('map','#g-nes-46',"document.querySelector('.mapcta').click()"),
   ('zoom','#g-nes-46',"document.querySelector('.ghead>.hasdrw').click()"),
   ('join','#arcade',"[...document.querySelectorAll('button')].find(b=>/Join market/.test(b.textContent)).click()"),
   ('share','#g-nes-46',"document.querySelector('[data-share]').click()"),
   ('filters','#basket-mystuff',"[...document.querySelectorAll('button')].find(b=>/^Filters/.test(b.textContent.trim())).click()"),
   ('sort','#watchlist',"[...document.querySelectorAll('button')].find(b=>/Recently added/.test(b.textContent)).click()")]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for md in ('dd','dl','pd','pl'):
        ctx,pg,errs=page(b,md[0]=='p',md[1]=='l',SEED+';'+IMG+W+";try{localStorage.setItem('ck-watch',JSON.stringify([{ref:'g:nes:46',c:1,e:0,at:1,t:'Adventures of Lolo 2',cat:'nes'}]))}catch(e){}")
        pg.goto(BASE+'#home');pg.wait_for_timeout(1200)
        for n,r,js in D:
            go(pg,r,2600)
            try:pg.evaluate(js);pg.wait_for_timeout(1500)
            except Exception as e:print('NOPE',md,n,str(e)[:80])
            pg.screenshot(path=f'{OUT}/{md}_{n}.png')
            pg.keyboard.press('Escape');pg.wait_for_timeout(300)
            pg.evaluate("document.querySelectorAll('.modal:not([hidden])').forEach(m=>m.hidden=true)")
        print(md,[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
