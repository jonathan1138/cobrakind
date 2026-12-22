# (Dec 21) JD video: the market sheet flashed the old blue for a frame on every tab switch. Sample every frame for 0.6 s after each switch
# (top tabs, Trends' own tabs, a sideways drag in Trends) and after opening the page and going back: no sheet (real or picture copy) may
# ever show #18223a (24,34,58) or the gold edge in dark mode
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
F=0
SAMPLE="""()=>new Promise(r=>{const bad=new Set();let n=0;const t0=performance.now();const f=()=>{n++;document.querySelectorAll('.hotb.mpb').forEach(e=>{const c=getComputedStyle(e);const v=c.backgroundImage+' '+c.backgroundColor;if(/24, 34, 58|245, 184, 46/.test(v))bad.add((e.closest('.ckpushl,.ckunder')?'copy ':'')+v.slice(0,70))});
 if(performance.now()-t0<600)requestAnimationFrame(f);else r([n,[...bad]])};requestAnimationFrame(f)})"""
def swipe(cdp,pg,x,y,dx):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    for k in range(1,13):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*k/12,'y':y+k*.5}]});pg.wait_for_timeout(16)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg);pg.goto(BASE+'#home');pg.wait_for_timeout(900)
    def chk(lbl,act):
        global F
        pg.evaluate("()=>{window.__s=null}")
        h=pg.evaluate_handle(SAMPLE);act();res=h.json_value();print(f'{lbl:28} frames {res[0]:3}  bad {res[1]}')
        if res[1]:F+=1
        pg.wait_for_timeout(500)
    chk('open market',lambda:pg.evaluate("location.hash='#games'"));pg.wait_for_timeout(2500)
    for t in ['Stats','Trends','Lots','Reviews','Top 100','Recent']:
        chk('top tab '+t,lambda t=t:pg.evaluate("t=>[...document.querySelectorAll('.mptabs .pill')].find(x=>x.textContent.trim()===t).click()",t))
    chk('top tab Trends',lambda:pg.evaluate("[...document.querySelectorAll('.mptabs .pill')].find(x=>x.textContent.trim()==='Trends').click()"))
    for v in ['hot','deal','none']:
        chk('trends tab '+v,lambda v=v:pg.evaluate("v=>document.querySelector('.mpvt [data-mpv=\"'+v+'\"]').click()",v))
    pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})");pg.wait_for_timeout(300)
    chk('drag in Trends',lambda:swipe(cdp,pg,300,600,-220))
    chk('back to Markets',lambda:pg.evaluate("history.back()"))
    print(errs);ctx.close();b.close()
print('FAILS',F)
