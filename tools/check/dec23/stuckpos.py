exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
def drag(cdp,pg,x,y,dy):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    for k in range(1,15):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y+dy*k/14}]});pg.wait_for_timeout(16)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg);pg.goto(BASE+'#games');pg.wait_for_timeout(3000)
    for k in range(2):drag(cdp,pg,210,700,-450);pg.wait_for_timeout(700)
    for t in ['st','rec','lots']:
        pg.evaluate("t=>document.querySelector('.mptabs [data-mpt=\"'+t+'\"]').click()",t);pg.wait_for_timeout(1300)
        q="()=>{const p=document.querySelector('.hotb.mpb>.mppanel'),b=p.querySelector(':scope>.mpvw,:scope>.mptf,:scope>.mplots>.mplbar'),t=document.querySelector('.mptabs').getBoundingClientRect();return [Math.round((b.getBoundingClientRect().top-t.bottom)*10)/10,p.scrollTop]}"
        a=pg.evaluate(q);pg.evaluate("()=>{document.querySelector('.hotb.mpb>.mppanel').scrollTop=300}");pg.wait_for_timeout(300);z=pg.evaluate(q)
        print(t,'bar top below tabs: at rest',a,'scrolled',z)
