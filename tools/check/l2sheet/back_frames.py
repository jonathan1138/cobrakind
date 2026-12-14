import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
REC="""(()=>{window.__f=[];const t0=performance.now();const f=()=>{const p=document.querySelector('#app #band .mppanel'),u=document.querySelector('.ckunder');window.__f.push([Math.round(performance.now()-t0),Math.round(scrollY),p?Math.round(p.scrollTop):-1,u?1:0,document.body.classList.contains('ckback')?1:0,Math.round(document.getElementById('app').getBoundingClientRect().top),location.hash]);if(performance.now()-t0<1600)requestAnimationFrame(f)};requestAnimationFrame(f)})()"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,'');cdp=ctx.new_cdp_session(pg)
    T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
    def drag(x,y0,y1,steps=16):
        T('touchStart',[{'x':x,'y':y0}])
        for i in range(1,steps+1):T('touchMove',[{'x':x,'y':y0+(y1-y0)*i/steps}]);pg.wait_for_timeout(16)
        T('touchEnd',[]);pg.wait_for_timeout(1200)
    mk=sys.argv[1] if len(sys.argv)>1 else 'games'
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500);go(pg,'#'+mk,2500)
    for n in range(int(sys.argv[2]) if len(sys.argv)>2 else 2):drag(200,600,250)
    print('before',pg.evaluate("[scrollY,document.querySelector('#band .mppanel').scrollTop]"))
    r=pg.evaluate("(()=>{const h=[...document.querySelectorAll('#band .mph2')].find(e=>/Top gainers/.test(e.textContent));const a=h.parentElement.querySelectorAll('a.mpli')[1];a.scrollIntoView({block:'center'});const q=a.getBoundingClientRect();return [q.left+30,q.top+q.height/2,a.getAttribute('href'),q.top]})()")
    print('tap',r);pg.touchscreen.tap(r[0],r[1]);pg.wait_for_timeout(2000);print('at',pg.evaluate('location.hash'))
    T('touchStart',[{'x':6,'y':420}])
    for i in range(1,19):T('touchMove',[{'x':6+i*16,'y':420}]);pg.wait_for_timeout(12)
    pg.evaluate(REC);T('touchEnd',[]);pg.wait_for_timeout(1900)
    F=pg.evaluate('window.__f');prev=None
    for f in F:
        k=tuple(f[1:])
        if k!=prev:print(f);prev=k
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
