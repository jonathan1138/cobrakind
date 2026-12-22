# (Dec 21) JD: top market tabs are tap only; a sideways drag inside Trends flips Trends' own tabs (Most wanted -> Hottest and back)
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
F=0
def swipe(cdp,pg,x,y,dx):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    for k in range(1,13):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*k/12,'y':y+k*.5}]});pg.wait_for_timeout(16)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(900)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#games',4000)
    top=lambda:pg.evaluate("()=>document.querySelector('.mptabs .pill.on').textContent.trim()")
    sub=lambda:pg.evaluate("()=>{const o=document.querySelector('.mpvt .pill.on');return o?o.textContent.trim():null}")
    tap=lambda t:pg.evaluate("t=>{const b=[...document.querySelectorAll('.mptabs .pill')].find(x=>x.textContent.trim()===t);b.click()}",t)
    tap('Stats');pg.wait_for_timeout(900);pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})");pg.wait_for_timeout(300)
    swipe(cdp,pg,300,600,-220);r1=top();print('Stats + swipe left -> top tab',r1)
    if r1!='Stats':F+=1
    tap('Trends');pg.wait_for_timeout(900);pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})");pg.wait_for_timeout(300)
    s0=sub();swipe(cdp,pg,300,600,-220);s1=sub();t1=top();swipe(cdp,pg,90,600,220);s2=sub()
    print('Trends:',s0,'-> swipe left ->',s1,'(top',t1,') -> swipe right ->',s2)
    if not(s0=='Most wanted' and s1=='Hottest' and t1=='Trends' and s2=='Most wanted'):F+=1
    print(errs);ctx.close();b.close()
print('FAILS',F)
