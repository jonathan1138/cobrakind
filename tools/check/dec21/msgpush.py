exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
import sys
light=len(sys.argv)>1
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,light,SEED+';'+IMG);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#messages',2500)
    pg.evaluate('scrollTo(0,document.documentElement.scrollHeight)');pg.wait_for_timeout(800)
    print('list scrollY',pg.evaluate('scrollY'),'pinned',pg.evaluate("!!document.querySelector('.pfw>.pfh.mppin,.mppin')"))
    pg.evaluate("""()=>{window.__T=[];const t0=performance.now();const f=()=>{const n=document.getElementById('ckpushn'),c=n&&n.querySelector('.ulapp');__T.push([Math.round(performance.now()-t0),scrollY,c?Math.round(c.getBoundingClientRect().top):null,!!document.body.classList.contains('ckpushing')]);if(performance.now()-t0<1600)requestAnimationFrame(f)};requestAnimationFrame(f)}""")
    pg.tap('#app .thg a.thr');pg.wait_for_timeout(1800)
    T=pg.evaluate('__T');last=None
    for r in T:
        k=tuple(r[1:])
        if k!=last:print(r);last=k
    print('final scrollY',pg.evaluate('scrollY'),location:=pg.evaluate('location.hash'))
    ctx.close();b.close()
