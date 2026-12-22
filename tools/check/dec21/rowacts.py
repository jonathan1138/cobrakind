# (Dec 21) JD: swiping a holding shows Photo and Price too. Swipe the first row: four actions show; Price opens the paid editor; Photo opens photos
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
F=0
def swipe(cdp,pg,x,y,dx):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    for k in range(1,11):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*k/10,'y':y}]});pg.wait_for_timeout(16)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(600)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg)
    pg.goto(BASE+'#home');pg.wait_for_timeout(900)
    for what in ('price','photo'):
        go(pg,'#basket-mystuff',2500);pg.evaluate("document.querySelector('.pflist').scrollIntoView({block:'start'})");pg.wait_for_timeout(300)
        r=pg.evaluate("()=>{const r=document.querySelector('.pflist>.pfr .pfrf').getBoundingClientRect();return [r.left+r.width*.6,r.top+r.height/2]}")
        swipe(cdp,pg,r[0],r[1],-260)
        st=pg.evaluate("()=>{const r=document.querySelector('.pflist>.pfr');return [r.classList.contains('open'),getComputedStyle(r.querySelector('.pfrf')).transform,[...r.querySelectorAll('.pfra .pfx')].map(b=>b.innerText.trim()+':'+Math.round(b.getBoundingClientRect().left))]}")
        print(what,st)
        if what=='price':pg.screenshot(path='/tmp/ks/rowacts.png',clip={'x':0,'y':max(0,r[1]-70),'width':390,'height':140})
        if not st[0] or len(st[2])!=4:F+=1
        pg.click('.pflist>.pfr .pfra [data-pfpaid]' if what=='price' else '.pflist>.pfr .pfra [data-pfph]');pg.wait_for_timeout(900)
        o=pg.evaluate("()=>{const m=document.getElementById('intm');return m.hidden?null:[m.querySelector('h2')&&m.querySelector('h2').textContent.slice(0,40),!!m.querySelector('input')]}")
        print('  opened',o)
        if not o:F+=1
        pg.evaluate("()=>{const x=document.querySelector('#intm [data-close]');x&&x.click()}");pg.wait_for_timeout(400)
    print(errs);ctx.close();b.close()
print('FAILS',F)
