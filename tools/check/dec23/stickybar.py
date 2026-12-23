exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
CSS="""html body #app .hotb.mpb>.mppanel>:is(.mptf,.mprvsw,.mpvw),html body #app .hotb.mpb>.mppanel>.mplots>.mplbar{position:sticky!important;top:0;z-index:6}
html body #app .hotb.mpb>.mppanel>.mptf,html body #app .hotb.mpb>.mppanel>.mprvsw{box-shadow:0 0 0 9px var(--sheetbg,#131c30)!important}"""
def drag(cdp,pg,x,y,dy):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    for k in range(1,15):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y+dy*k/14}]});pg.wait_for_timeout(16)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
FT="""()=>new Promise(r=>{const p=document.querySelector('.hotb.mpb>.mppanel');p.scrollTop=0;const T=[];let last=performance.now(),k=0;const f=t=>{T.push(t-last);last=t;p.scrollTop+=12;if(++k<150)requestAnimationFrame(f);else{T.sort((a,b)=>a-b);r([Math.round(T[Math.floor(T.length/2)]*10)/10,Math.round(T[Math.floor(T.length*.95)]*10)/10,T.filter(x=>x>20).length])}};requestAnimationFrame(f)})"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for sticky in (False,True,False,True):
        ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg);pg.goto(BASE+'#games');pg.wait_for_timeout(3000)
        if sticky:pg.add_style_tag(content=CSS)
        for k in range(3):drag(cdp,pg,210,700,-450);pg.wait_for_timeout(700)
        out=[]
        for t in ['st','act','lots','rv']:
            pg.evaluate("t=>document.querySelector('.mptabs [data-mpt=\"'+t+'\"]').click()",t);pg.wait_for_timeout(1500)
            ft=pg.evaluate(FT)
            y=pg.evaluate("()=>{const p=document.querySelector('.hotb.mpb>.mppanel'),b=p.querySelector('.mptf,.mprvsw,.mpvw,.mplbar');return b?[Math.round(b.getBoundingClientRect().top-p.getBoundingClientRect().top),Math.round(p.scrollTop)]:null}")
            out.append((t,ft,y))
        print('sticky' if sticky else 'plain ',out);ctx.close()
