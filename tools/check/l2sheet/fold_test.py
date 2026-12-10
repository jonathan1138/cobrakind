import sys;sys.path.insert(0,'.')
from harness import *
from playwright.sync_api import sync_playwright
light='light' in sys.argv
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,light,"try{localStorage.setItem('ck-lfjs','1')}catch(e){}" if 'js' in sys.argv else '')
    pg.goto(BASE);pg.wait_for_timeout(1200);go(pg,'phone-apple-iphone',2500)
    S=pg.evaluate("(()=>{const bk=document.querySelector('.book.gbk');return Math.round(bk.getBoundingClientRect().top+scrollY-65)})()");print('S',S)
    for y,n in [(int(S*.3),'a'),(int(S*.65),'b'),(S,'c')]:
        pg.evaluate(f"window.scrollTo({{top:{y},behavior:'instant'}})");pg.wait_for_timeout(120)
        pg.screenshot(path=f'/tmp/fold_{n}{"_l" if light else ""}.png')
    pg.wait_for_timeout(600);print('settled from S',pg.evaluate('scrollY'))
    pg.evaluate("window.scrollTo({top:%d,behavior:'instant'})"%int(S*.3));pg.wait_for_timeout(700);print('settle from 30%%',pg.evaluate('scrollY'))
    pg.evaluate("window.scrollTo({top:%d,behavior:'instant'})"%int(S*.6));pg.wait_for_timeout(700);print('settle from 60%%',pg.evaluate('scrollY'))
    # touch drag up on a column
    pg.evaluate("window.scrollTo({top:0,behavior:'instant'})");pg.wait_for_timeout(400)
    cdp=ctx.new_cdp_session(pg)
    def drag(y0,y1,steps=20,ms=12):
        cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':100,'y':y0}]})
        for i in range(1,steps+1):
            cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':100,'y':y0+(y1-y0)*i/steps}]});pg.wait_for_timeout(ms)
        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    drag(700,400,20,30);pg.wait_for_timeout(100)
    print('after slow drag up 300: scrollY',pg.evaluate('scrollY'),'list',pg.evaluate("document.querySelector('.lvcol.ca').scrollTop"))
    pg.wait_for_timeout(3200);print('then settled',pg.evaluate('scrollY'))
    pg.evaluate("window.scrollTo({top:0,behavior:'instant'})");pg.wait_for_timeout(400)
    drag(700,470,8,8);pg.wait_for_timeout(3200)
    print('fling up from open: scrollY',pg.evaluate('scrollY'),'list',pg.evaluate("document.querySelector('.lvcol.ca').scrollTop"))
    drag(600,200,10,8);pg.wait_for_timeout(3200)
    print('after fling up: scrollY',pg.evaluate('scrollY'),'list',pg.evaluate("document.querySelector('.lvcol.ca').scrollTop"))
    drag(200,600,10,8);pg.wait_for_timeout(1500)
    print('after fling down: scrollY',pg.evaluate('scrollY'),'list',pg.evaluate("document.querySelector('.lvcol.ca').scrollTop"))
    drag(200,600,10,8);pg.wait_for_timeout(1500)
    print('after 2nd fling down: scrollY',pg.evaluate('scrollY'),'list',pg.evaluate("document.querySelector('.lvcol.ca').scrollTop"))
    go(pg,'phone-nokia-3310',2000);print('new page scrollY',pg.evaluate('scrollY'),'styled',pg.evaluate("document.querySelector('.ghead>*').style.transform"))
    print(errs);b.close()
