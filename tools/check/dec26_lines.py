# Dec 26: Expand all on one line with the switch / search box; a console page's switch never moves; room under Most items
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
def ok(a,v,x=''):
    global F
    if not v:F+=1;print('FAIL',a,x)
Q="""()=>{const b=[...document.querySelectorAll('#app .cgbar')].find(e=>!e.closest('[inert]'));if(!b)return null;const x=b.querySelector('.slall'),p=x.previousElementSibling,r=x.getBoundingClientRect(),q=p&&p.getBoundingClientRect();return {t:x.textContent,open:document.querySelectorAll('#app section.cg.open').length,line:q?Math.abs((r.top+r.bottom)/2-(q.top+q.bottom)/2)<=2&&q.right<=r.left:null,fit:document.documentElement.scrollWidth<=innerWidth,right:Math.round(b.getBoundingClientRect().right-r.right)}}"""
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,ph,'');W=pg.wait_for_timeout;pg.goto(BASE+'#home');W(4000)
        for h in('#consoles','#mconsoles','#peras','#pgenres','#cdecades','#argenres','#areras','#hhgenres','#hheras'):
            go(pg,h,2000);r=pg.evaluate(Q);ok((ph,h),r and r['line'] and r['fit'] and r['right']<=1,r)
            if h in('#consoles','#peras'):
                pg.screenshot(path=f'/tmp/ln_{int(ph)}_{h[1:]}.png')
                pg.evaluate("[...document.querySelectorAll('#app .cgbar .slall')].find(e=>!e.closest('[inert]')).click()");W(300);n=pg.evaluate(Q);ok((ph,h,'opens'),n['t']=='Collapse all' and n['open']>1,n)
                pg.evaluate("[...document.querySelectorAll('#app .cgbar .slall')].find(e=>!e.closest('[inert]')).click()");W(300)
        go(pg,'#consoles',2000)
        pg.evaluate("[...document.querySelectorAll('#app .cgbar .seg button')].find(e=>/Most/.test(e.textContent)).click()");W(1200);r=pg.evaluate(Q);ok((ph,'most first'),r is None or r['line'],r)
        pg.locator('#app .bsr input').first.press_sequentially('atari',delay=60);W(900);ok((ph,'search'),pg.evaluate("document.querySelector('#app .bsr input').value")=='atari');pg.screenshot(path=f'/tmp/ln_{int(ph)}_search.png')
        go(pg,'#peras',2000);b=pg.locator('#app .cgbar .bsr input');b.press_sequentially('gorgar',delay=60);W(900);ok((ph,'search in bar'),pg.evaluate("[...document.querySelectorAll('#app .bsr input')].some(e=>e.value==='gorgar')"));pg.screenshot(path=f'/tmp/ln_{int(ph)}_psearch.png')
        h=pg.evaluate("Object.keys(window.PK||{}).length")
        go(pg,'#p-atari2600',3000)
        if not pg.locator('[data-tab=hw]').count():go(pg,'#console-atari2600',3000)
        T="()=>{const s=[...document.querySelectorAll('#app .seg')].find(e=>e.querySelector('[data-tab=hw]')&&!e.closest('[inert]'));return s?[s.getBoundingClientRect().top+scrollY,s.previousElementSibling.className,s.getBoundingClientRect().top]:null}"
        P=[pg.evaluate(T)]
        if P[0]:
            pg.evaluate("[...document.querySelectorAll('#app .seg [data-tab=hw]')].find(e=>!e.closest('[inert]')).scrollIntoView({block:'center'})");W(300);P=[pg.evaluate(T)];pg.screenshot(path=f'/tmp/ln_{int(ph)}_console.png')
            for t in('hw','lots','games'):pg.evaluate("t=>[...document.querySelectorAll('#app .seg [data-tab='+t+']')].find(e=>!e.closest('[inert]')).click()",t);W(900);P.append(pg.evaluate(T))
            ok((ph,'switch still'),max(p[0] for p in P)-min(p[0] for p in P)<=1 and max(p[2] for p in P)-min(p[2] for p in P)<=2,P)
        else:ok((ph,'console page'),0,pg.evaluate("location.hash"))
        go(pg,'#by-pokemon-tcg-ptype',1500);pg.wait_for_function("[...document.querySelectorAll('#app .pchips')].some(e=>!e.closest('[inert]')&&e.nextElementSibling)",timeout=30000);W(900);g=pg.evaluate("()=>{const a=[...document.querySelectorAll('#app .pchips')].find(e=>!e.closest('[inert]')),r=[...a.children].map(e=>e.getBoundingClientRect().bottom);return a.nextElementSibling.getBoundingClientRect().top-Math.max(...r)}");ok((ph,'pills'),12<=g<=18,g);pg.screenshot(path=f'/tmp/ln_{int(ph)}_type.png')
        for h in('#pokemon-sealed','#mtg-sealed'):
            go(pg,h,3000);g=pg.evaluate("()=>{const a=[...document.querySelectorAll('#app .bsr')].find(e=>!e.closest('[inert]')),c=[...document.querySelectorAll('#app .pchips')].find(e=>!e.closest('[inert]'));return Math.min(...[...c.children].map(e=>e.getBoundingClientRect().top))-a.getBoundingClientRect().bottom}");ok((ph,h,'gap'),12<=g<=20 if ph else g>=8,g)
        pg.screenshot(path=f'/tmp/ln_{int(ph)}_sealed.png')
        ok((ph,errs),not [e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
print('FAILS',F)
