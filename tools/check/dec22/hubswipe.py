# Markets page phone gestures (JD, Dec 22): drag the card sideways -> next/previous group; the card is the standard pull-up sheet
# (push up a little -> docks under the pinned ruler, header recedes; pull down -> back)
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
F=[]
def ok(c,m):print(('ok   ' if c else 'FAIL ')+m);(None if c else F.append(m))
def drag(pg,cdp,x0,y0,dx,dy,n=12,wait=900):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x0,'y':y0}]})
    for k in range(1,n+1):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x0+dx*k/n,'y':y0+dy*k/n}]});pg.wait_for_timeout(16)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(wait)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        L='light' if light else 'dark'
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg);pg.goto(BASE+'#home');pg.wait_for_timeout(2200)
        h0=pg.evaluate("location.hash")
        drag(pg,cdp,300,600,-110,0);h1=pg.evaluate("location.hash");ok(h1=='#m-vehicles',f'{L} card drag left -> next group ({h0} -> {h1})')
        drag(pg,cdp,120,600,110,0);h2=pg.evaluate("location.hash");ok(h2=='#m-items',f'{L} card drag right -> back ({h2})')
        cen=pg.evaluate("()=>{const v=document.querySelector('.hubvt'),c=v.querySelector('.pill.cen'),vr=v.getBoundingClientRect(),cr=c.getBoundingClientRect();return [c.dataset.mpv,Math.round(cr.left+cr.width/2-(vr.left+vr.width/2))]}")
        ok(cen[0]=='items' and abs(cen[1])<=2,f'{L} ruler centred on it {cen}')
        # vertical drags are not sideways swipes
        drag(pg,cdp,200,650,0,-90,n=10,wait=1000)
        st=pg.evaluate("()=>{const r=document.querySelector('#app .hubrw').getBoundingClientRect(),h=document.querySelector('body>header').getBoundingClientRect(),c=document.querySelector('#app .puhub>.pfh').getBoundingClientRect(),he=document.querySelector('#app .hubhd').getBoundingClientRect();return {y:scrollY,ruler:Math.round(r.top),bar:Math.round(h.bottom),cardTop:Math.round(c.top),rb:Math.round(r.bottom),heroBottom:Math.round(he.bottom)}}")
        print('  ',st);ok(abs(st['ruler']-st['bar'])<=1 and abs(st['cardTop']-st['rb'])<=8,f'{L} small push up -> glides to the pinned ruler');ok(pg.evaluate("location.hash")=='#m-items',f'{L} no group change on a vertical drag')
        pg.screenshot(path=f'/tmp/ks/hs_{L}_up.png')
        drag(pg,cdp,200,400,0,80,n=10,wait=1000)
        ok(pg.evaluate("scrollY")==0,f'{L} small pull down -> back to top ({pg.evaluate("scrollY")})')
        # docked: the list scrolls inside the sheet, the ruler stays
        drag(pg,cdp,200,650,0,-90,n=10,wait=1000);pg.evaluate("document.querySelector('.puhub .pfscroll').scrollTop=600");pg.wait_for_timeout(300)
        r=pg.evaluate("()=>[Math.round(document.querySelector('#app .hubrw').getBoundingClientRect().top),document.querySelector('.puhub .pfscroll').scrollTop]");ok(r[0]==54 and r[1]==600,f'{L} docked list scrolls inside, ruler stays {r}')
        drag(pg,cdp,300,500,-110,0);ok(pg.evaluate("document.querySelector('.puhub .pfscroll').scrollTop")==0 and pg.evaluate("Math.round(document.querySelector('#app .hubrw').getBoundingClientRect().top)")==54,f'{L} new group starts at its top, still docked')
        print('  errs',[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
    b.close()
print('FAILS',len(F),F)
