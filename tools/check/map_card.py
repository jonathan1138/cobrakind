"""Map sheet list card (phones), real touches through CDP: drag the card up (frame by frame, by transform), it settles at the top;
   the list scrolls; pull down at its top sends it back to half; tap the grab bar; a pull down from half closes the sheet.
   python3 tools/check/map_card.py [light]"""
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,LT,'');cdp=ctx.new_cdp_session(pg)
    T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
    TOP="(()=>{const c=document.querySelector('#mplist');if(!c)return null;const r=c.getBoundingClientRect();return [Math.round(r.top),Math.round(r.height),c.dataset.state]})()"
    def drag(y0,y1,steps=16,x=200,wait=900,log=None):
        T('touchStart',[{'x':x,'y':y0}]);fr=[]
        for i in range(1,steps+1):
            T('touchMove',[{'x':x,'y':y0+(y1-y0)*i/steps}]);pg.wait_for_timeout(16)
            if log:fr.append(pg.evaluate(log))
        T('touchEnd',[]);
        after=[]
        if log:
            for k in range(14):pg.wait_for_timeout(25);after.append(pg.evaluate(log))
        pg.wait_for_timeout(wait);return fr,after
    pg.goto(BASE+'#home');pg.wait_for_timeout(1200);go(pg,'#g-snes-1674',3000)
    print('map button',pg.evaluate("(()=>{const b=document.querySelector('[data-mapit]');if(b)b.click();return !!b})()"));pg.wait_for_timeout(2500)
    t0=pg.evaluate(TOP);print('card at rest',t0)
    y=t0[0]+20
    fr,af=drag(y,y-300,log="Math.round(document.querySelector('#mplist').getBoundingClientRect().top)")
    jumps=lambda L,lim:[(i,L[i-1],L[i]) for i in range(1,len(L)) if abs(L[i]-L[i-1])>lim]
    print('up frames',fr,'settle',af,'jumps>40',jumps(fr+af,40),'->',pg.evaluate(TOP))
    print('blur off while moving',pg.evaluate("getComputedStyle(document.querySelector('#mplist')).backdropFilter"))
    rows="document.querySelector('#mplist .maprows')"
    t1=pg.evaluate(TOP);drag(t1[0]+200,t1[0]+60);print('list scrolls',pg.evaluate(rows+'.scrollTop'),pg.evaluate(TOP))
    pg.evaluate(rows+'.scrollTop=0');pg.wait_for_timeout(200)
    fr,af=drag(t1[0]+120,t1[0]+420,log="Math.round(document.querySelector('#mplist').getBoundingClientRect().top)")
    print('down at list top frames',fr[:5],'settle',af[-3:],'jumps>40',jumps(fr+af,40),'->',pg.evaluate(TOP))
    pg.locator('#mplist .mlgrab').tap();pg.wait_for_timeout(600);print('grab tap',pg.evaluate(TOP));pg.locator('#mplist .mlgrab').tap();pg.wait_for_timeout(600);print('grab tap',pg.evaluate(TOP))
    t2=pg.evaluate(TOP);drag(t2[0]+10,t2[0]+400,wait=900);print('pull down from half closes',pg.evaluate("[!document.querySelector('#mplist')||document.querySelector('#intm').hidden]"))
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
