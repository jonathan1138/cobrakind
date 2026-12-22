# (Dec 21) data files are kept on the phone: the second open of the app downloads (almost) nothing from data/, and pages still work
from playwright.sync_api import sync_playwright
import time
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
    pg=ctx.new_page();R=[];errs=[]
    pg.on('request',lambda r:R.append(r.url) if '/data/' in r.url else None);pg.on('pageerror',lambda e:errs.append(str(e)))
    def visit(lbl):
        R.clear();t=time.time();pg.goto('http://localhost:8765/index.html#home');pg.wait_for_timeout(4000)
        for h in ['#m-items','#games','#search']:pg.evaluate("h=>location.hash=h",h);pg.wait_for_timeout(3000)
        n=len(R);ok=pg.evaluate("()=>!!document.querySelector('#srq')&&!/did not load/.test(document.getElementById('app').innerText)")
        keys=pg.evaluate("async()=>{try{const k=await caches.keys();const c=await caches.open(k[0]);return [k,(await c.keys()).length]}catch(e){return String(e)}}")
        print(f'{lbl}: data downloads {n}, search works {ok}, cache {keys}');return n,ok
    a=visit('first open');c=visit('second open')
    if c[0]>a[0]*0.1 or not c[1] or not a[1]:F+=1
    print('errors',errs[:3]);b.close()
print('FAILS',F)
