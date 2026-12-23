exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
import sys
MK=sys.argv[1] if len(sys.argv)>1 else '#pokemon'
def drag(cdp,pg,x,y,dy):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    for k in range(1,15):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y+dy*k/14}]});pg.wait_for_timeout(16)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
ST="()=>{const b=document.querySelector('.hotb.mpb');return [Math.round(scrollY),document.documentElement.scrollHeight-innerHeight,Math.round(b.getBoundingClientRect().top),b.classList.contains('mppin'),b.classList.contains('attop')]}"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg);pg.goto(BASE+MK);pg.wait_for_timeout(3000)
    pg.evaluate("t=>document.querySelector('.mptabs [data-mpt=\"'+t+'\"]').click()",'lots');pg.wait_for_timeout(1500)
    for k in range(2):drag(cdp,pg,210,700,-450);pg.wait_for_timeout(800)
    print('docked',pg.evaluate(ST))
    for v in ['want','coll','sale','want']:
        pg.evaluate("v=>{window.__tr=[];const t0=performance.now();const f=()=>{const b=document.querySelector('.hotb.mpb');if(b)window.__tr.push(Math.round(b.getBoundingClientRect().top));if(performance.now()-t0<1500)requestAnimationFrame(f)};requestAnimationFrame(f);document.querySelector('[data-mpls=\"'+v+'\"]').click()}",v)
        pg.wait_for_timeout(1800);tr=pg.evaluate("window.__tr");print(v,pg.evaluate(ST),'card top min/max during',min(tr),max(tr),'n lots',pg.evaluate("document.querySelectorAll('.mplots .lotr').length"))
    print(errs[:2])
