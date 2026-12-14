"""Basket holdings on the L2 sheet (phones), with real touches through CDP, the same way l2sheet/pull_down.py drives the market:
   drag the page up -> the card rises and docks under the header, the band recedes; inside, the list scrolls; at its top a pull
   down brings the card back; a small pull springs back; the tab taps up and down; rows swipe; ⋯ opens the action sheet.
   Records scrollY each frame while dragging to catch jumps. python3 tools/check/baskets/portfolio_sheet.py [light]"""
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;tag='l' if LT else 'k'
R=['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','hw:snes:0','g:nes:100','pm:1','g:switch2:153','g:cdi:1724','g:snes:239','g:snes:1561','g:snes:394','g:nes:200','g:nes:300','g:nes:400','g:nes:500','g:snes:500','g:snes:600']
colls=[{'id':'shelf','name':'SNES shelf','desc':'','side':'have','vis':'private','created':1,'items':[{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1+k} for k,r in enumerate(R)]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,LT,INIT);cdp=ctx.new_cdp_session(pg)
    T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
    def drag(y0,y1,steps=16,x=200,wait=1200,x1=None,log=None):
        x1=x if x1 is None else x1
        T('touchStart',[{'x':x,'y':y0}]);fr=[]
        for i in range(1,steps+1):
            T('touchMove',[{'x':x+(x1-x)*i/steps,'y':y0+(y1-y0)*i/steps}]);pg.wait_for_timeout(16)
            if log:fr.append(pg.evaluate(log))
        T('touchEnd',[]);pg.wait_for_timeout(wait);return fr
    SY="Math.round(scrollY)";CARD="Math.round(document.querySelector('.pfh').getBoundingClientRect().top)"
    INNER="Math.round((document.querySelector('.pfscroll')||{}).scrollTop||0)"
    jumps=lambda L,lim:[(i,L[i-1],L[i]) for i in range(1,len(L)) if abs(L[i]-L[i-1])>lim]
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500);go(pg,'#coll-shelf',2500)
    info=pg.evaluate("[LF.on,LF.S,document.querySelector('.pfh').classList.contains('mppin'),Math.round(document.querySelector('.pfh').getBoundingClientRect().height),innerHeight,Math.round(document.querySelector('header').getBoundingClientRect().bottom)]") if pg.evaluate("typeof LF!=='undefined'") else None
    S0=pg.evaluate("(()=>{const h=document.querySelector('.pfh');return [h.classList.contains('mppin'),Math.round(h.getBoundingClientRect().top),Math.round(h.getBoundingClientRect().height),innerHeight,Math.round(document.querySelector('header').getBoundingClientRect().bottom),getComputedStyle(document.querySelector('.pfh>.pfpull')).display]})()")
    print('start: pinned, card top, card height, screen, header bottom, tab',S0);pg.screenshot(path='/tmp/ks/pfs_%s_0.png'%tag)
    fr=drag(600,250,log=CARD);print('drag up frames (card top)',fr,'jumps>45',jumps(fr,45),'-> card',pg.evaluate(CARD),'scrollY',pg.evaluate(SY))
    fr2=drag(600,250,log=SY);print('second drag (dock click, page stays)',fr2[-3:],'card',pg.evaluate(CARD),'inner',pg.evaluate(INNER))
    rec=pg.evaluate("(()=>{const b=document.querySelector('.pfb'),cs=getComputedStyle(b);return [cs.transform.slice(0,40),cs.opacity]})()");print('band recedes',rec)
    pg.screenshot(path='/tmp/ks/pfs_%s_1.png'%tag)
    drag(600,350);print('list scrolls inside',pg.evaluate(INNER),'card',pg.evaluate(CARD))
    drag(350,600);print('list back up, card stays',pg.evaluate(INNER),pg.evaluate(CARD))
    pg.evaluate("document.querySelector('.pfscroll').scrollTop=0");pg.wait_for_timeout(300)
    fr3=drag(350,600,wait=1500,log=CARD);print('pull down at top frames',fr3,'jumps>45',jumps(fr3,45),'-> card',pg.evaluate(CARD),'scrollY',pg.evaluate(SY))
    drag(600,250);drag(600,250);pg.evaluate("document.querySelector('.pfscroll').scrollTop=0");pg.wait_for_timeout(400)
    d=pg.evaluate(CARD);drag(350,372,steps=14,wait=1500);print('small pull springs back',d,'->',pg.evaluate(CARD))
    pg.select_option('[data-pfsort]','name');pg.wait_for_timeout(1500);print('sort keeps it docked',pg.evaluate(CARD),pg.evaluate(SY),pg.evaluate("[...document.querySelectorAll('.pft2 b')].slice(0,2).map(b=>b.innerText).join(' | ')"))
    y=pg.evaluate("Math.round(document.querySelectorAll('.pfr')[2].getBoundingClientRect().top+30)")
    LEFT="Math.round(document.querySelectorAll('.pfr')[2].querySelector('.pfrf').getBoundingClientRect().left)"
    fr4=drag(y,y,x=320,x1=100,steps=14,wait=600,log=LEFT);print('row swipe frames',fr4,'jumps>30',jumps(fr4,30),'open',pg.evaluate("document.querySelectorAll('.pfr')[2].classList.contains('open')"),'card',pg.evaluate(CARD))
    pg.screenshot(path='/tmp/ks/pfs_%s_2.png'%tag)
    fr5=drag(y,y,x=150,x1=340,steps=12,wait=600,log=LEFT);print('row back',fr5[-3:],'open',pg.evaluate("document.querySelectorAll('.pfr')[2].classList.contains('open')"))
    pg.locator('.pfr .pfm summary').first.tap();pg.wait_for_timeout(400);print('action sheet',pg.evaluate("[!!document.querySelector('#intm .pfms'),document.querySelectorAll('#intm .pfms .pbtn').length]"));pg.locator('#intm [data-close]').tap();pg.wait_for_timeout(400)
    pg.locator('.pfh .pfpull').tap();pg.wait_for_timeout(1200);print('tab tap: down',pg.evaluate(SY),pg.evaluate(CARD))
    pg.locator('.pfh .pfpull').tap();pg.wait_for_timeout(1200);print('tab tap: up',pg.evaluate(SY),pg.evaluate(CARD))
    print('docked card bottom vs tab bar top',pg.evaluate("[Math.round(document.querySelector('.pfh').getBoundingClientRect().bottom),Math.round(document.querySelector('#tabbar').getBoundingClientRect().top)]"))
    print('tab bar always there',pg.evaluate("getComputedStyle(document.querySelector('#tabbar')).display"))
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
