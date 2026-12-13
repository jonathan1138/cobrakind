"""Basket holdings pull-up sheet on phones (the L2 sheet): tap or drag the tab, sort inside, swipe a row, drag down to close.
   python3 tools/check/baskets/portfolio_sheet.py [light]   (screenshots to /tmp/ks/pfs_*.png)"""
import sys,json;sys.path.insert(0,'/home/claude/work/arcade/tests')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;tag='l' if LT else 'k'
R=['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','hw:snes:0','g:nes:100','pm:1','g:switch2:153','g:cdi:1724','g:snes:239','g:snes:1561','g:snes:394','g:nes:200','g:nes:300']
colls=[{'id':'shelf','name':'SNES shelf','desc':'','side':'have','vis':'private','created':1,'items':[{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1+k} for k,r in enumerate(R)]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
DRAG="""(a)=>{const el=document.querySelector(a.sel),r=el.getBoundingClientRect(),x=r.left+r.width/2;let y=r.top+r.height/2;
 const T=y=>new Touch({identifier:1,target:el,clientX:x,clientY:y});
 el.dispatchEvent(new TouchEvent('touchstart',{touches:[T(y)],targetTouches:[T(y)],changedTouches:[T(y)],bubbles:true,cancelable:true}));
 let t=0;const step=()=>{y+=a.dy/8;document.dispatchEvent(new TouchEvent('touchmove',{touches:[T(y)],changedTouches:[T(y)],bubbles:true,cancelable:true}));};
 return new Promise(res=>{const iv=setInterval(()=>{step();if(++t>=8){clearInterval(iv);setTimeout(()=>{document.dispatchEvent(new TouchEvent('touchend',{touches:[],changedTouches:[T(y)],bubbles:true}));res()},30)}},16)})}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,LT,INIT)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500);go(pg,'#coll-shelf',2500)
    print('tab',pg.evaluate("(()=>{const t=document.querySelector('.pfh>.l2pull'),h=document.querySelector('.pfh'),a=t.getBoundingClientRect(),b=h.getBoundingClientRect();return [getComputedStyle(t).display,Math.round(a.left+a.width/2-(b.left+b.width/2)),Math.round(a.top-b.top)]})()"))
    pg.screenshot(path='/tmp/ks/pfs_%s_0.png'%tag)
    pg.evaluate(DRAG,{'sel':'.pfh .pfgrab','dy':-420});pg.wait_for_timeout(700)
    print('after drag up',pg.evaluate("[!!document.querySelector('#l2m .pfh'),(document.querySelector('#l2-h')||{}).innerText,document.querySelector('#l2m .pflist')?.clientHeight]"))
    pg.screenshot(path='/tmp/ks/pfs_%s_1.png'%tag)
    pg.select_option('#l2m [data-pfsort]','name');pg.wait_for_timeout(1500)
    print('sorted in sheet',pg.evaluate("[!!document.querySelector('#l2m .pfh'),[...document.querySelectorAll('#l2m .pft2 b')].slice(0,3).map(b=>b.innerText).join(' | ')]"))
    pg.evaluate("document.querySelector('#l2m .pflist').scrollTop=300");pg.wait_for_timeout(200)
    pg.evaluate("document.querySelectorAll('#l2m .pfr')[6].classList.add('open')");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ks/pfs_%s_2.png'%tag)
    pg.locator('#l2m [data-close]').click();pg.wait_for_timeout(600)
    print('closed',pg.evaluate("[!!document.querySelector('#l2m .pfh'),!!document.querySelector('.w .pfh')]"))
    pg.locator('.pfh>.l2pull').tap();pg.wait_for_timeout(700);print('tap opens',pg.evaluate("!!document.querySelector('#l2m .pfh')"))
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
