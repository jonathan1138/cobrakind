# Dec 26 10:09: your own posts on the board: filled You and initials in the side's colour, same row size, nobody else marked
import json,time
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
n=int(time.time()*1000);F=0
mk=lambda side,price,k,ph=[]:{'id':n-k,'side':side,'title':'F-Zero','price':price,'cat':'retro-video-games','href':'#g-snes-431','item':'snes431','condName':'Complete in box','cond':1,'days':'30 days','ts':n,'photos':ph}
PX='data:image/svg+xml;utf8,'+"<svg xmlns='http://www.w3.org/2000/svg' width='90' height='90'><rect width='90' height='90' fill='%23888'/></svg>"
OWN="localStorage.setItem('ck-posts',%s);"%json.dumps(json.dumps([mk('bid',190,1),mk('sell',420,2),mk('sell',470,3,[PX])]))
def ok(a,v,x=''):
    global F
    if not v:F+=1;print('FAIL',a,x)
Q="""()=>{const T=v=>{const p=document.createElement('i');p.style.color=`var(${v})`;document.body.append(p);const c=getComputedStyle(p).color;p.remove();return c},V=e=>e.offsetWidth&&!e.closest('[inert]');
return {me:[...document.querySelectorAll('.hmob .hmc.dpme')].filter(V).map(e=>{const w=T(e.classList.contains('a')?'--x-want':'--x-sell'),y=e.querySelector('.dpyou'),h=e.querySelector('.hmav'),P=e.querySelector('.dpart');return [y&&y.textContent,getComputedStyle(y).backgroundColor===w,h?getComputedStyle(h).backgroundColor===w:P?getComputedStyle(P,'::after').boxShadow.includes(w):false,h?'initials':'photo',Math.round(e.closest('.hmr').offsetHeight)]}),
o:[...new Set([...document.querySelectorAll('.hmob .hmc.dpc[data-dpk]:not(.dpme)')].filter(V).map(e=>Math.round(e.closest('.hmr').offsetHeight)))],bad:document.querySelectorAll('.hmc:not(.dpme) .dpyou').length}}"""
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,ph,OWN);pg.goto(BASE+'#g-snes-431');pg.wait_for_timeout(5500)
        for m in('light','dark'):
            pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",m);pg.wait_for_timeout(300)
            r=pg.evaluate(Q);ok((ph,m),len(r['me'])==3 and all(x[0]=='You' and x[1] and x[2] and x[4] in r['o'] for x in r['me']) and not r['bad'],r)
            pg.evaluate("()=>[...document.querySelectorAll('.hmob .hmc.dpme')].filter(e=>e.offsetWidth&&!e.closest('[inert]'))[0].scrollIntoView({block:'center'})");pg.wait_for_timeout(400);pg.screenshot(path=f'/tmp/om_{int(ph)}_{m}.png')
        ok((ph,errs),not [e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
print('FAILS',F)
