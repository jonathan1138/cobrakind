# search no results + page/market did-not-load states: mark shown, buttons work, light+dark
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image
F=[];P=[]
def chk(n,c):print(('ok  ' if c else 'FAIL'),n);c or F.append(n)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        L='light' if light else 'dark'
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#search',2500)
        pg.fill('#srq','zzqxv kkq');pg.wait_for_timeout(900)
        r=pg.evaluate("()=>{const e=document.querySelector('#srout .ckempty');return e&&{t:e.querySelector('b').textContent,mark:!!e.querySelector('svg path'),btn:[...e.querySelectorAll('button')].map(b=>b.textContent),sum:document.querySelector('#srsum').textContent}}")
        print(r);chk(L+' search no results block',r and 'zzqxv' in r['t'] and r['mark'] and r['btn']==['Clear search'] and r['sum']=='')
        p=f'/tmp/ks/es_{L}_search.png';pg.screenshot(path=p);P.append(p)
        pg.click('[data-srnoq]');pg.wait_for_timeout(700)
        chk(L+' clear search empties box and shows results',pg.evaluate("document.querySelector('#srq').value===''&&!document.querySelector('#srout .ckempty')"))
        ctx.close()
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG);H=lambda r:r.abort();ctx.route('**/data/**',H);pg.goto(BASE+'#games');pg.wait_for_selector('#app .ckerr',timeout=15000);pg.wait_for_timeout(400)
        r=pg.evaluate("()=>{const e=document.querySelector('#app .ckerr .ckempty');return e&&{t:e.querySelector('b').textContent,btn:[...e.querySelectorAll('.ckeb')].map(b=>b.textContent)}}");print(r)
        chk(L+' did-not-load page',bool(r) and r['btn']==['Try again'] and not pg.query_selector('#app .ckload'))
        p=f'/tmp/ks/es_{L}_err.png';pg.screenshot(path=p);P.append(p)
        ctx.unroute('**/data/**',H);pg.click('#app .ckeb.pri');pg.wait_for_timeout(3500)
        chk(L+' try again recovers',pg.evaluate("!document.querySelector('#app .ckerr')"))
        ctx.close()
    b.close()
I=[Image.open(p) for p in P];w,h=I[0].size
S=Image.new('RGB',(4*(w//2+10),h//2),'white')
for i,im in enumerate(I):S.paste(im.resize((w//2,h//2)),(i*(w//2+10),0))
S.save('/tmp/ks/es.png')
print('FAILS',len(F),F)
