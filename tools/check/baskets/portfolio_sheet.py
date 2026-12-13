"""Basket holdings dock on phones: drag the tab or title up (frame by frame), it docks and keeps its look; sort inside keeps it docked;
   swipe a row (frame by frame); drag down to put it back. Measures every frame for jumps.
   python3 tools/check/baskets/portfolio_sheet.py [light]   (screenshots to /tmp/ks/pfs_*.png)"""
import sys,json;sys.path.insert(0,'/home/claude/work/arcade/tests')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;tag='l' if LT else 'k'
R=['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','hw:snes:0','g:nes:100','pm:1','g:switch2:153','g:cdi:1724','g:snes:239','g:snes:1561','g:snes:394','g:nes:200','g:nes:300']
colls=[{'id':'shelf','name':'SNES shelf','desc':'','side':'have','vis':'private','created':1,'items':[{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1+k} for k,r in enumerate(R)]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
# drag: touches on the handle, frame by frame, recording the card top and header top each frame
DRAG="""(a)=>{const el=document.querySelector(a.sel),r=el.getBoundingClientRect(),x=r.left+(a.x||r.width/2);let y=r.top+r.height/2,X=x;
 const T=(X,y)=>new Touch({identifier:1,target:el,clientX:X,clientY:y});const log=[];
 const card=()=>{const c=document.querySelector(a.watch);return c?Math.round(c.getBoundingClientRect()[a.prop||'top']):null};
 el.dispatchEvent(new TouchEvent('touchstart',{touches:[T(X,y)],targetTouches:[T(X,y)],changedTouches:[T(X,y)],bubbles:true,cancelable:true}));log.push(card());
 let t=0;return new Promise(res=>{const step=()=>{if(a.dx)X+=a.dx/a.n;else y+=a.dy/a.n;el.dispatchEvent(new TouchEvent('touchmove',{touches:[T(X,y)],targetTouches:[T(X,y)],changedTouches:[T(X,y)],bubbles:true,cancelable:true}));
  requestAnimationFrame(()=>requestAnimationFrame(()=>{log.push(card());if(++t<a.n)setTimeout(step,a.ms||16);else{el.dispatchEvent(new TouchEvent('touchend',{touches:[],targetTouches:[],changedTouches:[T(X,y)],bubbles:true}));
   const after=[];let k=0;const f=()=>{after.push(card());if(++k<24)requestAnimationFrame(f);else res({during:log,after})};requestAnimationFrame(f)}}))};setTimeout(step,16)})}"""
def jumps(L,lim):
    return [ (i,L[i-1],L[i]) for i in range(1,len(L)) if L[i] is not None and L[i-1] is not None and abs(L[i]-L[i-1])>lim]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,LT,INIT)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500);go(pg,'#coll-shelf',2500)
    top0=pg.evaluate("Math.round(document.querySelector('.pfh').getBoundingClientRect().top)");look0=pg.evaluate("(()=>{const h=document.querySelector('.pfh'),cs=getComputedStyle(h);return [Math.round(h.getBoundingClientRect().left),Math.round(h.getBoundingClientRect().width),cs.borderTopLeftRadius,cs.backgroundColor,cs.paddingTop]})()")
    pg.screenshot(path='/tmp/ks/pfs_%s_0.png'%tag)
    R0=pg.evaluate(DRAG,{'sel':'.pfh .pfgrab','dy':-60,'n':6,'watch':'.pfh'});pg.wait_for_timeout(500)
    print('short pull sinks back',R0['during'],R0['after'][::3],pg.evaluate("[!document.querySelector('#pfdock'),Math.round(document.querySelector('.pfh').getBoundingClientRect().top)]"))
    R1=pg.evaluate(DRAG,{'sel':'.pfh .pfgrab','dy':-200,'n':10,'watch':'.pfh'});pg.wait_for_timeout(400)
    print('release glide',R1['after'][:12])
    print('drag up: start',top0,'frames',R1['during'][:4],'...',R1['during'][-2:],'settle',R1['after'][-1],'jumps>40',jumps(R1['during'],40))
    look1=pg.evaluate("(()=>{const h=document.querySelector('#pfdock .pfh');if(!h)return null;const cs=getComputedStyle(h);return [Math.round(h.getBoundingClientRect().left),Math.round(h.getBoundingClientRect().width),cs.borderTopLeftRadius,cs.backgroundColor,cs.paddingTop]})()")
    print('same look',look0,look1,'| first frame moved by',(R1['during'][1]-top0) if R1['during'][1] is not None else None)
    print('docked',pg.evaluate("[!!document.querySelector('#pfdock .pfh'),document.querySelector('#pfdock .pflist').clientHeight,Math.round(document.querySelector('#pfdock .pfh').getBoundingClientRect().bottom),innerHeight]"))
    pg.screenshot(path='/tmp/ks/pfs_%s_1.png'%tag)
    pg.select_option('#pfdock [data-pfsort]','name');pg.wait_for_timeout(1500)
    print('sorted docked',pg.evaluate("[!!document.querySelector('#pfdock .pfh'),[...document.querySelectorAll('#pfdock .pft2 b')].slice(0,3).map(b=>b.innerText).join(' | ')]"))
    pg.evaluate("document.querySelector('#pfdock .pflist').scrollTop=240");pg.wait_for_timeout(200)
    R2=pg.evaluate(DRAG,{'sel':'#pfdock .pfr:nth-child(6) .pfrf','x':300,'dx':-220,'n':14,'watch':'#pfdock .pfr:nth-child(6) .pfrf','prop':'left'})
    print('row swipe frames',R2['during'],'settle',R2['after'][-1],'jumps>30',jumps(R2['during'],30),'open',pg.evaluate("document.querySelector('#pfdock .pfr:nth-child(6)').classList.contains('open')"))
    pg.screenshot(path='/tmp/ks/pfs_%s_2.png'%tag)
    R3=pg.evaluate(DRAG,{'sel':'#pfdock .pfr:nth-child(6) .pfrf','x':330,'dx':200,'n':12,'watch':'#pfdock .pfr:nth-child(6) .pfrf','prop':'left'})
    print('row back frames',R3['during'],'settle',R3['after'][-1],'open',pg.evaluate("document.querySelector('#pfdock .pfr:nth-child(6)').classList.contains('open')"))
    R4=pg.evaluate(DRAG,{'sel':'#pfdock .pfgrab','dy':300,'n':16,'watch':'.pfh'});pg.wait_for_timeout(500)
    print('drag down frames',R4['during'][:3],'...',R4['after'][-3:],'jumps>40',jumps(R4['during']+R4['after'],40),'back on page',pg.evaluate("[!document.querySelector('#pfdock'),!!document.querySelector('.w .pfh'),Math.round(document.querySelector('.w .pfh').getBoundingClientRect().top)]"),'was',top0)
    pg.locator('.pfh .pfpull').tap();pg.wait_for_timeout(700)
    pg.evaluate("document.querySelector('#pfdock .pflist').scrollTop=200");pg.wait_for_timeout(150)
    RL=pg.evaluate(DRAG,{'sel':'#pfdock .pfr:nth-child(5) .pft2','dy':150,'n':8,'watch':'#pfdock .pfh'});pg.wait_for_timeout(300)
    print('list not at top: card stays',RL['during'][-1],'still docked',pg.evaluate("!!document.querySelector('#pfdock')"))
    pg.evaluate("document.querySelector('#pfdock .pflist').scrollTop=0");pg.wait_for_timeout(150)
    RT=pg.evaluate(DRAG,{'sel':'#pfdock .pfr:nth-child(4) .pft2','dy':80,'n':6,'watch':'#pfdock .pfh'});pg.wait_for_timeout(500)
    print('list at top, short pull: follows',RT['during'],'settles',RT['after'][::4],'still docked',pg.evaluate("!!document.querySelector('#pfdock')"))
    RD=pg.evaluate(DRAG,{'sel':'#pfdock .pfr:nth-child(4) .pft2','dy':260,'n':12,'watch':'.pfh'});pg.wait_for_timeout(600)
    print('list at top, long pull: follows',RD['during'][:4],'jumps>40',jumps(RD['during']+RD['after'],40),'undocked',pg.evaluate("[!document.querySelector('#pfdock'),Math.round(document.querySelector('.w .pfh').getBoundingClientRect().top)]"))
    pg.locator('.w .pfr .pfm summary').first.tap();pg.wait_for_timeout(400)
    print('menu sheet',pg.evaluate("(()=>{const m=document.querySelector('#intm .pfms .bxmenu');if(!m)return null;const b=m.lastElementChild.getBoundingClientRect();const e=document.elementFromPoint(b.left+b.width/2,b.top+b.height/2);return [m.contains(e),m.children.length,document.querySelector('#pfms-h').innerText]})()"));pg.screenshot(path='/tmp/ks/pfs_%s_menu.png'%tag)
    pg.locator('#intm .pfms [data-pfpaid]').tap();pg.wait_for_timeout(500);print('menu button works',pg.evaluate("[!document.querySelector('#ckask').hidden,(document.querySelector('#cka-h')||{}).innerText,document.querySelectorAll('.w .pfr .pfm .bxmenu').length]"))
    pg.locator('#ckask button',has_text='Cancel').click();pg.wait_for_timeout(300)
    pg.locator('.pfh .pfpull').tap();pg.wait_for_timeout(700);print('tap docks',pg.evaluate("!!document.querySelector('#pfdock .pfh')"));pg.screenshot(path='/tmp/ks/pfs_%s_3.png'%tag)
    pg.locator('#pfdock .pfundock').tap();pg.wait_for_timeout(700);print('chevron undocks',pg.evaluate("!document.querySelector('#pfdock')"))
    go(pg,'#coll-shelf',1500);pg.evaluate("scrollTo(0,300)");pg.wait_for_timeout(300)
    RP=pg.evaluate(DRAG,{'sel':'.w .pfr:nth-child(3) .pfrf','x':300,'dx':-200,'n':12,'watch':'.w .pfr:nth-child(3) .pfrf','prop':'left'})
    print('on-page row swipe',RP['during'],'glide',RP['after'][:8])
    RS=pg.evaluate(DRAG,{'sel':'.pfh .pfgrab','dy':-250,'n':10,'watch':'.pfh'});pg.wait_for_timeout(400)
    print('dock after page scroll',RS['during'][:3],RS['after'][-1],pg.evaluate("Math.round(document.querySelector('#pfdock .pfh').getBoundingClientRect().top)"))
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
