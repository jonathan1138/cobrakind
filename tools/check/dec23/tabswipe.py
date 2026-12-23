# (Dec 23) JD: swipe to change inside each market tab. Recent / Stats (time frame), Lots (For sale / Wanted / Collections), Reviews
# (Positive / Negative): swipe left = next, right = back; a short drag springs back; Trends still flips its ruler; a drag on Recent's
# shelves scrolls the shelf, not the time frame
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
F=0
def swipe(cdp,pg,x,y,dx,steps=12):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    for k in range(1,steps+1):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*k/steps,'y':y+k*.4}]});pg.wait_for_timeout(16)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(1300)
def chk(n,c):
    global F
    print(('ok   ' if c else 'FAIL ')+n);F+=not c
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#games',3500)
        L='light ' if light else 'dark '
        tap=lambda t:pg.evaluate("t=>document.querySelector('.mptabs [data-mpt=\"'+t+'\"]').click()",t)
        on=lambda sel:pg.evaluate("s=>{const o=document.querySelector(s+' button.on,'+s+' .pill.on');return o?o.textContent.trim():null}",sel)
        def pos(sel):
            pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})");pg.wait_for_timeout(300)
            return pg.evaluate("s=>{const b=document.querySelector(s).getBoundingClientRect();return Math.round(b.bottom+120)}",sel)
        for t,sel in [('act','.mptf'),('lots','.mplseg'),('rv','.mprvsw')]:
            tap(t);pg.wait_for_timeout(1500);y=pos(sel);a=on(sel)
            swipe(cdp,pg,320,y,-200);b1=on(sel);swipe(cdp,pg,100,y,200);c=on(sel);swipe(cdp,pg,320,y,-30);d=on(sel)
            chk(L+t+f' swipe left {a} -> {b1}',b1 and b1!=a);chk(L+t+f' swipe right back -> {c}',c==a);chk(L+t+f' short drag stays {d}',d==a)
            tf=pg.evaluate("document.querySelector('.mppanel').style.transform");chk(L+t+' panel back in place',tf in ('','none'))
        tap('rec');pg.wait_for_timeout(1800);y=pos('.mptf');a=on('.mptf')
        sh=pg.evaluate("()=>{const s=document.querySelector('.mprec .bkexsc');if(!s)return null;const r=s.getBoundingClientRect();return [Math.round(r.top+r.height/2),s.scrollLeft]}")
        if sh:
            swipe(cdp,pg,320,sh[0],-200);b1=on('.mptf');sl=pg.evaluate("document.querySelector('.mprec .bkexsc').scrollLeft")
            chk(L+f'recent shelf drag keeps time frame {a}->{b1} (shelf {sh[1]}->{sl})',b1==a)
        yh=pg.evaluate("()=>{const h=document.querySelector('.mprec h3,.mprec h2,.mprec .bkexh,.mprec b');const r=(h||document.querySelector('.mptf')).getBoundingClientRect();return Math.round(r.top+r.height/2)+(h?0:40)}")
        swipe(cdp,pg,320,yh,-200);chk(L+'recent swipe left on a heading '+str(on('.mptf')),on('.mptf')!=a)
        tap('st');pg.wait_for_timeout(1500);pos('.mpvt');s0=pg.evaluate("document.querySelector('.mpvt .pill.on').textContent.trim()")
        swipe(cdp,pg,320,650,-200);s1=pg.evaluate("document.querySelector('.mpvt .pill.on').textContent.trim()");chk(L+f'trends ruler still flips {s0}->{s1}',s1!=s0)
        if errs and any('PAGEERR' in e for e in errs):print(errs);F+=1
        ctx.close()
    b.close()
print('FAILS',F)
