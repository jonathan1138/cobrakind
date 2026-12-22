# (Dec 21) Search page survives a failed catalog download: one failure retries quietly; three show Try again, which then loads
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for fails in (1,3):
        n={'k':0}
        ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W)
        def h(route,req,n=n,fails=fails):
            if n['k']<fails: n['k']+=1; route.abort()
            else: route.fallback()
        # (Dec 22) Search now reads the ready-made data/search_idx.json first and falls back to the full catalogs: both are failed here
        n2={'k':0}
        def h2(route,req,n=n2,fails=fails):
            if n['k']<fails: n['k']+=1; route.abort()
            else: route.fallback()
        pg.route('**/data/search_idx.json',h);pg.route('**/data/search.json',h2)
        pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#search',5000)
        has=pg.evaluate("()=>!!document.querySelector('#srq')");tr=pg.evaluate("()=>!!document.getElementById('rtry')")
        print('fails',fails,'search shown',has,'try again',tr,'attempts',n['k'])
        if fails==1 and not has: F+=1
        if fails==3:
            if not tr: F+=1
            else:
                pg.click('#rtry');pg.wait_for_timeout(3000);ok=pg.evaluate("()=>!!document.querySelector('#srq')");print(' after Try again',ok)
                if not ok:F+=1
        ctx.close()
    b.close()
print('FAILS',F)
