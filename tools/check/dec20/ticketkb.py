# Dec 20 night (JD video: tap the ticket's price, keyboard up, the price went off screen; dragging to find it closed the ticket).
# Phone, simulated iPhone keyboard (336px; KBOFF shifts the screen like iOS). Checks: price centred above the keyboard; dragging the
# ticket's content down while typing does not close it and keeps the keyboard; dragging the content with no keyboard does not close
# it either (a ticket only closes from its grab bar / title row); dragging the grab bar still closes it.
import sys,os;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check/dec20')
from harness import *
from playwright.sync_api import sync_playwright
src=open('/home/claude/cobrakind/tools/check/dec20/kbkeep.py').read()
FAKE=src.split('FAKE=r"""')[1].split('"""')[0]
F=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for off in (0,150):
        ctx,pg,errs=page(b,True,False,FAKE%(336,off));cdp=ctx.new_cdp_session(pg)
        T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
        pg.goto(BASE+'#home');pg.wait_for_timeout(1200);go(pg,'#g-snes-431',2500)
        pg.evaluate("document.querySelector('#app [data-act]').click()");pg.wait_for_timeout(1000)
        st=lambda:pg.evaluate("(()=>{const m=document.getElementById('intm');const i=document.getElementById('pprice');const r=i&&i.getBoundingClientRect();return {open:!m.hidden,focus:document.activeElement===i,top:r&&Math.round(r.top),bot:r&&Math.round(r.bottom),vis:[visualViewport.offsetTop,visualViewport.offsetTop+visualViewport.height]}})()")
        print('off',off,'opened',st())
        pg.locator('#pprice').tap();pg.wait_for_timeout(1300);a=st();print(' tapped price',a)
        if not(a['open'] and a['focus'] and a['top']>=a['vis'][0]+4 and a['bot']<=a['vis'][1]-20):F.append(('price not in view',off,a))
        pg.screenshot(path=f'/tmp/ks/ticket_kb_{off}.png')
        # drag the content down while typing
        r=pg.evaluate("(()=>{const s=document.querySelector('#intm .sheet');const r=s.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height*.55]})()")
        T('touchStart',[{'x':r[0],'y':r[1]}])
        for i in range(1,15):T('touchMove',[{'x':r[0],'y':r[1]+i*18}]);pg.wait_for_timeout(16)
        T('touchEnd',[]);pg.wait_for_timeout(900);c=st();print(' dragged while typing',c)
        if not c['open']:F.append(('closed while typing',off))
        if not c['focus']:F.append(('keyboard dropped by drag',off))
        pg.evaluate("document.activeElement.blur()");pg.wait_for_timeout(500)
        T('touchStart',[{'x':r[0],'y':r[1]}])
        for i in range(1,15):T('touchMove',[{'x':r[0],'y':r[1]+i*18}]);pg.wait_for_timeout(16)
        T('touchEnd',[]);pg.wait_for_timeout(900);d=st();print(' dragged content, no keyboard',d)
        if not d['open']:F.append(('closed from content',off))
        g=pg.evaluate("(()=>{const s=document.querySelector('#intm .sheet');const h=s.querySelector('.sheethd')||s;const r=h.getBoundingClientRect();return [r.left+r.width/2,r.top+8]})()")
        T('touchStart',[{'x':g[0],'y':g[1]}])
        for i in range(1,20):T('touchMove',[{'x':g[0],'y':g[1]+i*24}]);pg.wait_for_timeout(16)
        T('touchEnd',[]);pg.wait_for_timeout(1000);e=st();print(' dragged grab bar',e)
        if e['open']:F.append(('grab bar did not close',off))
        F.extend([x for x in errs if 'ERR_FAILED' not in x]);ctx.close()
    b.close()
print('FAILS',len(F),F)
