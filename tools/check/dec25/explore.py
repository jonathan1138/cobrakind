# Dec 25: the picked Market / Explore tile shows (idea 1): exactly one at a time, right after the tap and once the page is in.
# The phone keeps the page before behind (inert) for swipe back; that copy keeps its own mark
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=[]
P="()=>[...document.querySelectorAll('#app a.brbrowse,#app .brquick a')].filter(e=>e.offsetParent&&!e.closest('[inert],[aria-hidden=true]')&&/1(\\.5)?px inset/.test(getComputedStyle(e).boxShadow)).map(e=>(e.querySelector('b')||e).textContent.trim().slice(0,22))"
N="()=>[...document.querySelectorAll('#app .brquick a')].filter(e=>e.offsetParent&&!e.closest('[inert],[aria-hidden=true]')).length"
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph,hubs in((True,('#games','#pokemon','#coins','#cars')),(False,('#games','#mtg'))):
        ctx,pg,errs=page(br,ph,ph,'');W=pg.wait_for_timeout;pg.goto(BASE+hubs[0]);W(4500)
        for h in hubs:
            go(pg,h,3500);pg.wait_for_function("([...document.querySelectorAll('#app a.brbrowse')].some(e=>e.offsetParent&&!e.closest('[inert]')))",timeout=15000);W(500);r=pg.evaluate(P)
            if r!=['Market']:F.append((ph,h,r))
            for t in [x for x in ('By maker','By genre','By rarity','By set','By mint','By make','By color') if pg.evaluate("t=>[...document.querySelectorAll('#app .brquick a b')].some(e=>e.offsetParent&&!e.closest('[inert]')&&e.textContent.trim()===t)",x)][:2]:
                go(pg,h,2800);pg.wait_for_function("t=>[...document.querySelectorAll('#app .brquick a')].some(e=>e.offsetParent&&!e.closest('[inert]')&&e.querySelector('b').textContent.trim()===t)",arg=t,timeout=15000);W(500);pg.evaluate("t=>[...document.querySelectorAll('#app .brquick a')].find(e=>e.offsetParent&&!e.closest('[inert]')&&e.querySelector('b').textContent.trim()===t).click()",t);W(60);a=pg.evaluate(P);W(5000);b=pg.evaluate(P);n=pg.evaluate(N);print(ph,h,t,'| after tap',a,'| loaded',b,n)
                if a not in([t],[]) or (n and b!=[t]):F.append((ph,h,t,a,b))
                if n:
                    pg.evaluate("[...document.querySelectorAll('#app a.brbrowse')].find(e=>e.offsetParent&&!e.closest('[inert]')).click()");W(2500);c=pg.evaluate(P)
                    if c!=['Market']:F.append((ph,h,t,'back to Market',c))
        F+=[e for e in errs if 'PAGEERR' in e];ctx.close()
print('FAILS',len(F));[print(' ',x) for x in F]
