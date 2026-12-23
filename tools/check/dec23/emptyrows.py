# (Dec 23) the real iPhone flash: Trends row covers started as empty boxes (.rthi[data-lth]) and were drawn a frame or more later. Every frame
# after a swipe back, a Trends tab change and opening the market, no row on screen may show an empty cover box
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
F=0
SAMPLE="""(ms)=>{window.__pf=null;let n=0,bad=0,mx=0;const t0=performance.now();const f=()=>{n++;let c=0;for(const e of document.querySelectorAll('.rthi[data-lth]')){const r=e.getBoundingClientRect();if(r.width&&r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth&&getComputedStyle(document.getElementById('app')).visibility!=='hidden')c++}if(c){bad++;mx=Math.max(mx,c)}
 if(performance.now()-t0<ms)requestAnimationFrame(f);else window.__pf=[n,bad,mx]};requestAnimationFrame(f)}"""
def swipe(cdp,pg,x,y,dx):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    for k in range(1,15):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*k/14,'y':y+k*.3}]});pg.wait_for_timeout(16)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg);pg.goto(BASE+'#home');pg.wait_for_timeout(900)
        def chk(lbl,act):
            global F
            pg.evaluate(SAMPLE,1500);act();pg.wait_for_function('window.__pf',timeout=20000);n,bad,mx=pg.evaluate('window.__pf')
            print(('light ' if light else 'dark  ')+f'{lbl:22} frames {n:3} with empty covers {bad} (most {mx})');F+=bad>0;pg.wait_for_timeout(500)
        chk('open market',lambda:pg.evaluate("location.hash='#games'"));pg.wait_for_timeout(2000)
        pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})");pg.wait_for_timeout(600)
        for v in ['hot','deal','want']:chk('trends tab '+v,lambda v=v:pg.evaluate("v=>document.querySelector('.mpvt [data-mpv=\"'+v+'\"]').click()",v))
        for t in range(2):
            r=pg.evaluate("()=>{const r=document.querySelector('a.hrow').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}")
            pg.touchscreen.tap(r[0],r[1]);pg.wait_for_timeout(2500)
            chk('swipe back',lambda:swipe(cdp,pg,4,500,330));pg.wait_for_timeout(1200)
        ctx.close()
    b.close()
print('FAILS',F)
