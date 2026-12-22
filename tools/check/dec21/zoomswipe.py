# (Dec 21) JD: swipe down to close photos. Full-screen viewer: a long swipe down closes it (the item sheet stays), a short one springs back,
# a tap still zooms, a drag while zoomed does not close; the item sheet itself still closes from a swipe that starts on its photo
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
F=0
def drag(cdp,pg,x,y0,dy,steps=10,dt=16):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y0}]})
    for k in range(1,steps+1):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y0+dy*k/steps}]});pg.wait_for_timeout(dt)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(700)
def tap(cdp,pg,x,y):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]});pg.wait_for_timeout(40);cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(500)
Zo=lambda pg:pg.evaluate("()=>!!document.getElementById('ckzoom')")
Sh=lambda pg:pg.evaluate("()=>!document.getElementById('intm').hidden")
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg)
    pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#basket-mystuff',2500);pg.evaluate("document.querySelector('.pflist').scrollIntoView({block:'start'})");pg.wait_for_timeout(300)
    pg.locator('.pflist>.pfr .pfrf').first.click(position={'x':150,'y':18});pg.wait_for_timeout(900)
    def openz():
        pg.locator('#intm button[data-zoom]').first.click();pg.wait_for_timeout(700)
    openz();r=[Zo(pg)]
    drag(cdp,pg,195,420,60,steps=10,dt=40);r.append(('short swipe keeps it',Zo(pg),pg.evaluate("()=>{const t=document.querySelector('#ckzoom .zt');return t&&t.style.transform}")))
    tap(cdp,pg,195,420);zs=pg.evaluate("()=>document.getElementById('ckzoom').classList.contains('zd')");r.append(('tap zooms',zs))
    drag(cdp,pg,195,420,300);r.append(('drag while zoomed keeps it',Zo(pg)))
    tap(cdp,pg,195,420);drag(cdp,pg,195,420,300);r.append(('swipe down closes viewer',not Zo(pg),'sheet still open',Sh(pg)))
    print(r)
    if not r[0] or not r[1][1] or not r[2][1] or not r[3][1] or not r[4][1] or not r[4][3]:F+=1
    g=pg.evaluate("()=>{const r=document.querySelector('#intm .dtgt').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/3]}")
    drag(cdp,pg,g[0],g[1],350);ok=not Sh(pg);print('sheet closes from its photo',ok)
    if not ok:F+=1
    print(errs);ctx.close();b.close()
print('FAILS',F)
