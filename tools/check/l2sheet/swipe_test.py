# Edge-swipe back test on phone: tap through real links, then pull from the left edge and see where we land.
import sys,os;sys.path.insert(0,'/home/claude/work/arcade/tests')
from harness import *
from playwright.sync_api import sync_playwright
SEED=open(os.path.join(os.path.dirname(__file__),'seed_deal_chat.js')).read()
def run(flows):
  with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for name,start,steps in flows:
     ctx,pg,errs=page(b,True,False,SEED);cdp=ctx.new_cdp_session(pg)
     H=lambda:pg.evaluate("location.hash")
     def swipe(y=420):
        cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':6,'y':y}]})
        for i in range(1,19):
            cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':6+i*16,'y':y}]});pg.wait_for_timeout(12)
        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(1500)
     def tap(sel):
        el=pg.locator(sel+' >> visible=true').first;el.scroll_into_view_if_needed();el.tap();pg.wait_for_timeout(1300)
     if 1:
        pg.goto(BASE+start);pg.wait_for_timeout(1800);log=[H()]
        for s in steps:
            try:
                if s=='<':swipe();log.append('<'+H())
                else:tap(s);log.append(H())
            except Exception as e:log.append('ERR '+s+' '+str(e)[:80]);break
        print(name.ljust(16),' -> '.join(log))
        print('   errors',[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
    b.close()
F=[
 ('chat arrow',   '#home',['#tabbar [data-tab=messages]','.thr a, a.thr','[data-toinbox]','<','<']),
 ('chat arrow x3','#home',['#tabbar [data-tab=messages]','.thr a, a.thr','[data-toinbox]','.thr a, a.thr','[data-toinbox]','<','<']),
 ('member',       '#pm-852-market',['a[href^="#u-"]','[data-goback]','<','<']),
 ('crumb pingpong','#m-items',['a[href="#pinball"]','a[href^="#pm-"]','.crumb a[href="#pinball"]','a[href^="#pm-"]','<','<','<']),
 ('messages',     '#home',['#tabbar [data-tab=messages]','.thr a, a.thr','<','<']),
 ('market item',  '#m-items',['a[href="#pinball"]','a[href^="#pm-"]','<','<']),
 ('tabs chain',   '#home',['#tabbar [data-tab=watchlist]','#tabbar [data-tab=messages]','#tabbar [data-tab=collections]','<','<','<']),
 ('tab back+forth','#home',['#tabbar [data-tab=watchlist]','#tabbar [data-tab=messages]','#tabbar [data-tab=watchlist]','#tabbar [data-tab=messages]','<','<']),
]
if __name__=='__main__':run(F)
