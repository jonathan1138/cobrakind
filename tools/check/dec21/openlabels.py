# opening a market: tab labels are never covered by the Trends bar, first covers drawn within a few frames; light lens is blue
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
F=[]
def chk(n,c):print(('ok  ' if c else 'FAIL'),n);c or F.append(n)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        L='light' if light else 'dark'
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);pg.goto(BASE+'#markets');pg.wait_for_timeout(2500)
        pg.evaluate("location.hash='#games'")
        cov=[];thumbs=None
        for k in range(30):
            r=pg.evaluate("""()=>{const t=[...document.querySelectorAll('body>#app .mptabs .pill')];if(!t.length)return null;const out=t.map(p=>{const r=p.getBoundingClientRect();const e=document.elementFromPoint(r.left+r.width/2,r.bottom-6);return !e||p.contains(e)||!(e.closest('.mpvw'))});
              const th=[...document.querySelectorAll('body>#app .mppanel.mp-st .hrow .rthi')].slice(0,3).map(x=>x.children.length>0);return {ok:out.every(Boolean),th,pin:!!document.querySelector('body>#app .hotb.mpb.mppin')}}""")
            if r:
                cov.append(r['ok'])
                if thumbs is None and all(r['th']) and r['th']:thumbs=k*50
            pg.wait_for_timeout(50)
        chk(L+' labels never under the bar while opening',all(cov) and len(cov)>5)
        chk(L+' first covers drawn quickly ('+str(thumbs)+'ms)',thumbs is not None and thumbs<=400)
        if light:
            c=pg.evaluate("getComputedStyle(document.querySelector('body>#app .mpvt .pill.cen')).color");chk('light chosen name is blue css '+c,c=='rgb(64, 136, 248)')
        pg.screenshot(path=f'/tmp/ks/ol_{L}.png')
        ctx.close()
    b.close()
print('FAILS',len(F),F)
