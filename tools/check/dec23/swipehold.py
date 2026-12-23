exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
def swipe(cdp,pg,x,y,dx):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    for k in range(1,15):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*k/14,'y':y+k*.3}]});pg.wait_for_timeout(16)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#games',3500);pg.evaluate("()=>{const d=HTMLImageElement.prototype.decode;HTMLImageElement.prototype.decode=function(){return d.call(this).then(()=>new Promise(r=>setTimeout(r,100)))}}")
        for t in range(3):
            pg.evaluate("()=>{document.querySelector('a.hrow').scrollIntoView({block:'center'})}");pg.wait_for_timeout(800)
            r=pg.evaluate("()=>{const r=document.querySelector('a.hrow').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}")
            pg.touchscreen.tap(r[0],r[1]);pg.wait_for_timeout(2500)
            pg.evaluate("()=>{window.__vh=[];const t0=performance.now();const f=()=>{const a=document.getElementById('app');window.__vh.push([Math.round(performance.now()-t0),getComputedStyle(a).visibility==='hidden'||Math.abs(a.getBoundingClientRect().left)>5?'hidden':'shown',document.querySelectorAll('.ckunder').length,location.hash]);if(performance.now()-t0<1500)requestAnimationFrame(f)};requestAnimationFrame(f)}")
            swipe(cdp,pg,4,500,330);pg.wait_for_timeout(1800)
            vh=pg.evaluate("window.__vh");hid=[x for x in vh if x[1]=='hidden' and x[3]=='#games'];bad=[x for x in hid if x[2]==0]
            print('light' if light else 'dark',t,pg.evaluate("location.hash"),'hidden frames',len(hid),'hidden with no copy under',len(bad),'final',pg.evaluate("getComputedStyle(document.getElementById('app')).visibility"))
        print(errs[:2]);ctx.close()
