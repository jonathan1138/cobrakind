exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#games',3000)
    pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})")
    for t in (300,600,1000,1500):
        pg.wait_for_timeout(t if t==300 else 400);print(t,'placeholders left',pg.evaluate("document.querySelectorAll('body>#app .mppanel.mp-st [data-lth]').length"),'of',pg.evaluate("document.querySelectorAll('body>#app .mppanel.mp-st .rthi').length"))
    pg.evaluate("[...document.querySelectorAll('body>#app .mpvt [data-mpv]')].find(b=>b.textContent==='Hottest'&&!b.classList.contains('cp')).click()");pg.wait_for_timeout(1200)
    print('after pick',pg.evaluate("document.querySelectorAll('body>#app .mppanel.mp-st [data-lth]').length"))
    pg.evaluate("document.querySelector('body>#app .mppanel.mp-st').scrollTop=900");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ks/thf.png')
    print(errs);ctx.close();b.close()
