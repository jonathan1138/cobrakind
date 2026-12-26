# Dec 25 23:36: title and description on sells (required) and wants (optional), right under the price; kept, editable, shown on the listing page
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
def ok(n,v,x=''):
    global F
    if not v:F+=1;print('FAIL',n,x)
GO="(b=>[b.disabled,b.textContent.trim()])(document.querySelector('#intm [data-go]'))"
ORD="""()=>{const y=s=>{const e=document.querySelector('#intm '+s);return e?e.getBoundingClientRect().top:null};return [y('#pprice'),y('[data-f=ptitle]'),y('[data-f=note]'),y('.pphotos'),y('[data-cond]')]}"""
P="JSON.parse(localStorage.getItem('ck-posts')||'[]')"
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,ph,'');W=pg.wait_for_timeout;pg.goto(BASE+'#g-n64-420');W(5000)
        key=pg.evaluate("Object.keys(localStorage).filter(k=>/post/.test(k)).join()")
        for m,side in(('dark','sell'),('light','want')):
            pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",m)
            pg.evaluate("w=>[...document.querySelectorAll('button,a')].find(e=>e.offsetWidth&&!e.closest('[inert]')&&e.textContent.includes('Post a '+w)).click()",side);W(900)
            o=pg.evaluate(ORD);ok((ph,side,'order'),None not in o and o[0]<o[1]<o[2]<min(o[3],o[4]),o)
            pg.locator('#pprice').fill('900' if side=='sell' else '3');W(150)
            if side=='sell':
                ok((ph,'title starts as the name'),pg.input_value('[data-f=ptitle]').startswith('Superman'))
                ok((ph,'needs description'),pg.evaluate(GO)==[True,'Add a description'],pg.evaluate(GO))
                pg.locator('[data-f=ptitle]').fill('');W(150);ok((ph,'needs title'),pg.evaluate(GO)==[True,'Add a title'],pg.evaluate(GO))
                pg.locator('[data-f=ptitle]').press_sequentially('Superman 64, my copy',delay=15)
                pg.locator('[data-f=note]').press_sequentially('Box has a crease, cart works.',delay=15);W(200)
                ok((ph,'typed'),pg.input_value('[data-f=note]')=='Box has a crease, cart works.' and pg.input_value('[data-f=ptitle]')=='Superman 64, my copy')
            ok((ph,side,'ready'),pg.evaluate(GO)[0] is False,pg.evaluate(GO))
            pg.evaluate("document.activeElement.blur()");W(150);pg.screenshot(path=f'/tmp/td_{int(ph)}_{side}.png')
            pg.locator('#intm [data-go]').click();W(1800);pg.evaluate("document.querySelectorAll('.modal').forEach(m=>m.hidden=true);document.querySelectorAll('.cel,[class*=celeb]').forEach(e=>e.remove())")
            pg.reload();W(4500)
            L=pg.evaluate("Object.keys(localStorage).map(k=>{try{return JSON.parse(localStorage[k])}catch(e){}}).filter(v=>Array.isArray(v)&&v[0]&&v[0].side&&'ltitle' in v[0]).flat()")
            p=next((x for x in L if x['side']==('sell' if side=='sell' else 'bid')),None)
            ok((ph,side,'saved after reload'),p and ((p['note'],p['ltitle'])==('Box has a crease, cart works.','Superman 64, my copy') if side=='sell' else p['note']==''),p)
        go(pg,'#me-posts',3000);h=pg.evaluate("[...document.querySelectorAll('a.mpt')].filter(a=>!a.closest('[inert]')).map(a=>[a.textContent,a.getAttribute('href')])");s=[x for x in h if 'my copy' in x[0]]
        ok((ph,'blotter title'),s,h)
        if s:
            go(pg,s[0][1],3000);t=pg.evaluate("[...document.querySelectorAll('.ppdesc')].filter(a=>!a.closest('[inert]')).map(a=>a.innerText)");ok((ph,'listing page'),any('my copy' in x for x in t) and any('crease' in x for x in t),t);pg.screenshot(path=f'/tmp/td_{int(ph)}_page.png',full_page=True)
            pg.evaluate("[...document.querySelectorAll('[data-pa=edit]')].find(e=>!e.closest('[inert]')).click()");W(2500)
            ok((ph,'edit keeps both'),pg.locator('[data-f=note]').count() and pg.input_value('[data-f=note]').startswith('Box') and pg.input_value('[data-f=ptitle]')=='Superman 64, my copy')
        ok((ph,errs),not [e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
print('FAILS',F)
