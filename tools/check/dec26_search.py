# Dec 26 11:13: every search field's hint is 14px; typed words 16px on a phone (no iPhone zoom), 14px with a mouse; the box keeps its height
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
Q="()=>[...document.querySelectorAll('input[type=search]')].filter(e=>e.offsetWidth&&!e.closest('[inert]')).map(e=>[e.placeholder.slice(0,40),getComputedStyle(e).fontSize,getComputedStyle(e,'::placeholder').fontSize,e.offsetHeight])"
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,True,INIT);pg.goto(BASE);pg.wait_for_timeout(1500);n=0
        for h,js in(('#search',None),('#pokemon-sealed',None),('#nes',None),('#all',None),('#watchlist',None),('#basket-mystuff',"[...document.querySelectorAll('#app button')].find(b=>b.offsetWidth&&b.textContent.trim().replace('＋','')=='Add').click()")):
            pg.goto(BASE+h);pg.wait_for_timeout(2500)
            if js:
                try:pg.evaluate(js);pg.wait_for_timeout(1500)
                except Exception as e:print('js',h,str(e)[:90])
            r=pg.evaluate(Q);n+=len(r);print(ph,h,r)
            for x in r:
                if x[2]!='14px' or x[1]!=('16px' if ph else '14px'):F+=1;print('FAIL',x)
        pg.screenshot(path=f'/tmp/sr_{int(ph)}.png')
        if not n:F+=1
        ctx.close()
print('FAILS',F)
