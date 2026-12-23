exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
import sys
OFF=len(sys.argv)>1 and sys.argv[1]=='off'
def swipe(cdp,pg,x,y,dx):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    for k in range(1,15):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*k/14,'y':y+k*.3}]});pg.wait_for_timeout(16)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[{'x':x+dx,'y':y+4}]})
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg);pg.goto(BASE+'#home');pg.wait_for_timeout(1200)
    lg=pg.evaluate("()=>{const r=document.querySelector('header .logo').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}")
    for k in range(5):pg.touchscreen.tap(lg[0],lg[1]);pg.wait_for_timeout(150)
    pg.wait_for_timeout(800);print('on?',pg.evaluate("localStorage.getItem('ck-flashrec')"),pg.evaluate("!!document.getElementById('ckrecb')"))
    if OFF:pg.evaluate("()=>{window.__ckKeep=function(){};window.__ckK=new Map()}")
    go(pg,'#games',3500);pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})");pg.wait_for_timeout(1500)
    for v in ['hot','deal','want','hot']:
        bx=pg.evaluate("v=>{const b=document.querySelector('.mpvt .pill:not(.cp)[data-mpv=\"'+v+'\"]');b.scrollIntoView({inline:'center',block:'nearest'});const r=b.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}",v);pg.wait_for_timeout(300);pg.touchscreen.tap(bx[0],bx[1]);pg.wait_for_timeout(1800)
    r=pg.evaluate("()=>{const r=document.querySelector('a.hrow').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}")
    pg.touchscreen.tap(r[0],r[1]);pg.wait_for_timeout(2500);swipe(cdp,pg,4,500,330);pg.wait_for_timeout(2500)
    pg.click('#ckrecb');pg.wait_for_timeout(300)
    t=pg.evaluate("([...document.querySelectorAll('body>div>pre')].pop()||{}).textContent||''")
    print(pg.evaluate("document.getElementById('ckrecb').textContent"));print(t[:3000]);pg.screenshot(path='/tmp/rec_panel.png');print(errs[:3])
