# (Dec 26) Baskets opens before its catalogs arrive: blanks the first time, the right figures after a restart; the final page, its scroll place and its buttons are as before
exec(open('/home/claude/cobrakind/tools/perf/baskets.py').read().split("with sync_playwright()")[0])
F=0
def ok(k,c,x=''):
    global F
    if not c:F+=1
    print('ok  ' if c else 'FAIL',k,x)
T="()=>['.hchips','.bkrow3','#bkmgr','.bkhc'].map(s=>{const e=document.querySelector('#app '+s);if(!e)return '';const c=e.cloneNode(true);c.querySelectorAll('.bkcolx,.hasdrw,.clfk,.clcar,.bkcg,svg,.obj').forEach(x=>x.remove());return c.textContent.replace(/\\s+/g,'')}).join('|')"
T0="()=>['.hchips','.bkrow3','#bkmgr','.bkhc'].map(s=>{const e=document.querySelector('#app '+s);return e?e.innerText.replace(/\\s+/g,' '):''}).join('|')"
G="()=>[...document.querySelectorAll('#app .bkrow3>*,#app .hchips')].map(e=>{const r=e.getBoundingClientRect();return [Math.round(r.top),Math.round(r.height)]})"
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,ph in((390,True),(1280,False)):
        ctx=br.new_context(viewport={'width':w,'height':844},is_mobile=ph,has_touch=ph);ctx.add_init_script("localStorage.setItem('ck-onb','1');"+INIT+";"+SEED)
        for run in(1,2):
            pg=ctx.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)[:200]));hold=[1]
            def h(r):
                u=r.request.url
                if '127.0.0.1' not in u:return r.fulfill(status=200,content_type='image/jpeg',body=JP) if r.request.resource_type=='image' else r.abort()
                r.continue_()
            pg.route('**/*',h);L=[]
            pg.route('**/data/pokemon.json',lambda r:L.append(r))   # one catalog held back until released
            if run==2:pg.add_init_script("caches.open=(o=>function(){return o.apply(this,arguments).then(c=>{const m=c.match.bind(c);c.match=u=>/pokemon.json$/.test(u)?Promise.resolve(undefined):m(u);return c})})(caches.open)")
            pg.goto(U+'#baskets');pg.wait_for_selector('#app .bkw2');pg.wait_for_timeout(2500);e=pg.evaluate(T);ge=pg.evaluate(G);wt=pg.evaluate("()=>!!document.querySelector('.bkwait')");pg.screenshot(path=f'/tmp/be{w}{run}.png')
            ok((w,run,'early'),wt==(run==1),e[:150])
            pg.evaluate("()=>{const s=document.querySelector('.pfscroll');if(s){scrollTo(0,9999);s.scrollTop=200}window.__y=[scrollY,s?s.scrollTop:0]}")
            pg.unroute('**/data/pokemon.json')
            for r in L:r.continue_()
            pg.wait_for_function("()=>!document.querySelector('.bkwait')&&document.querySelector('#app .bkw2 .clfk,#app .bkcolx,#app .bkw2 .hasdrw')",timeout=20000);pg.wait_for_timeout(1500)
            f=pg.evaluate(T);gf=pg.evaluate(G);pg.screenshot(path=f'/tmp/bf{w}{run}.png');ok((w,run,'explore'),pg.locator('#bkex .bkexm').count()==3)
            ok((w,run,'scroll kept'),pg.evaluate("()=>{const s=document.querySelector('.pfscroll');return JSON.stringify(window.__y)===JSON.stringify([scrollY,s?s.scrollTop:0])}"),pg.evaluate("()=>{const s=document.querySelector('.pfscroll');return [window.__y,scrollY,s&&s.scrollTop,s&&s.scrollHeight-s.clientHeight]}"))
            pg.evaluate("()=>{const s=document.querySelector('.pfscroll');if(s)s.scrollTop=0;scrollTo(0,0)}");pg.wait_for_timeout(400);gf=pg.evaluate(G)
            if run==2:ok((w,'same figures early'),e==f,next(((e[max(0,i-60):i+60],f[max(0,i-60):i+60]) for i in range(min(len(e),len(f))) if e[i]!=f[i]),(len(e),len(f))) if e!=f else '')
            ok((w,run,'no jump'),ge==gf,(ge,gf) if ge!=gf else '')
            b=pg.locator('#app [data-stadd]:visible').first;b.click();pg.wait_for_timeout(700);ok((w,run,'Add opens'),pg.locator('#intm:not([hidden])').count()==1);ok((w,run,'errors'),not E,E);pg.close()
        ctx.close()
print('FAILS',F)
