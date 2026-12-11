# Dock click (Dec 11): any upward swipe while the board is below the header stops exactly at the dock; nothing carries
# into the columns or the page below in the same gesture; the next swipe scrolls the column.
import sys;sys.path.insert(0,'.')
from harness import *
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,'light' in sys.argv,"try{localStorage.setItem('ck-lfjs','1')}catch(e){}" if 'js' in sys.argv else '')
    pg.goto(BASE);pg.wait_for_timeout(1200);go(pg,sys.argv[1] if len(sys.argv)>1 and sys.argv[1][0]!='-' and sys.argv[1] not in('js','light') else 'phone-apple-iphone',2500)
    S=pg.evaluate("(()=>{const bk=(document.querySelector('.book.gbk')||document.querySelector('#band.mpband .hotb.mpb'));return Math.round(bk.getBoundingClientRect().top+scrollY-65+2)})()");print('S',S,'max',pg.evaluate('document.documentElement.scrollHeight-innerHeight'))
    cdp=ctx.new_cdp_session(pg);peak=[0]
    pg.evaluate("window.__pk=0;addEventListener('scroll',()=>{__pk=Math.max(__pk,scrollY)},{passive:true})")
    def drag(x,y0,y1,steps,ms):
        cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y0}]})
        for i in range(1,steps+1):
            cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y0+(y1-y0)*i/steps}]});pg.wait_for_timeout(ms)
        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    col="(document.querySelector('.lvcol')||{scrollTop:0}).scrollTop"
    def case(name,x,y0,y1,steps,ms):
        pg.evaluate("window.scrollTo(0,0);__pk=0");pg.wait_for_timeout(500);pg.evaluate(col+"=0")
        drag(x,y0,y1,steps,ms);pg.wait_for_timeout(1500)
        print(f'{name:28} scrollY {pg.evaluate("scrollY")} (dock {S}) peak {pg.evaluate("__pk")} column {pg.evaluate(col)}')
    case('hard fling on header',200,500,100,6,8)
    case('hard fling on column',100,760,300,6,8)
    case('very long drag on column',100,780,60,30,16)
    case('soft short drag, slow',200,400,370,10,40)
    case('tiny nudge 10px',200,400,390,5,40)
    print('--- docked, next swipe scrolls the column:')
    pg.evaluate('scrollTo(0,%d)'%S);pg.wait_for_timeout(800);drag(100,520,220,12,16);pg.wait_for_timeout(1500);print('scrollY',pg.evaluate('scrollY'),'column',pg.evaluate(col))
    print(errs);b.close()
