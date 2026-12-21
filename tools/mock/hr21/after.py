exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#basket-mystuff',2800)
        print(pg.evaluate("""()=>[...document.querySelectorAll('.pflist>.pfr')].slice(0,3).map(r=>{const q=r.querySelector('.pfpdq'),u=r.querySelector('.pfrv>.pfpub');const a=q&&q.getBoundingClientRect(),c=u&&u.getBoundingClientRect();return [Math.round(r.getBoundingClientRect().height),a&&[a.width,a.height,Math.round(a.right)],c&&[c.width,c.height,Math.round(c.right)]]})"""))
        pg.evaluate("document.querySelector('.pflist').scrollIntoView({block:'start'})");pg.wait_for_timeout(300)
        pg.screenshot(path=f'/tmp/ks/hr_after_{int(light)}.png');ctx.close()
    b.close()
