# JD Dec 23 18:00-18:35: Post a want / Post a sell with the item facts; a crossing post shows the check-the-board sheet first.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
F=[]
def ok(c,m):print(('ok   ' if c else 'FAIL ')+m);(None if c else F.append(m))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in (True,False):
        ctx,pg,errs=page(b,phone,False,SEED+';'+IMG+W)
        if not phone: pg.set_viewport_size({'width':1100,'height':900})
        pg.goto(BASE+'#g-n64-413');pg.wait_for_timeout(3000)
        L=pg.evaluate("""()=>{const g=document.querySelector('.ghead>.gpost'),f=document.querySelector('.ghead>.figs'),a=document.querySelector('.ghead>.hasdrw'),r=e=>e.getBoundingClientRect();
          return {g:!!g,above:g&&r(g).bottom<=r(f).top+1,right:g&&r(g).left>=r(a).right-1,w:[...g.children].map(x=>Math.round(r(x).width)),dpact:!!document.querySelector('.dpb:not(.rvb)>.dpact'),map:!!document.querySelector('.dpb:not(.rvb)>.dph>.spine .mapcta')}}""")
        t='phone' if phone else 'desk'
        if phone:ok(L['g'] and L['above'],t+' buttons sit above the price bar '+str(L))
        if not phone:
            ok(L['right'],'desk buttons in the right column')
            # (JD, Dec 24 option A) desktop: the buttons sit at the right end of the price bar's row
            tp=pg.evaluate("(()=>{const r=e=>e.getBoundingClientRect();const g=r(document.querySelector('.ghead>.gpost')),f=r(document.querySelector('.ghead>.figs'));return [Math.round(g.left),Math.round(f.right),Math.round(g.top),Math.round(g.bottom),Math.round(f.top),Math.round(f.bottom)]})()")
            ok(tp[0]>=tp[1] and tp[2]<tp[5] and tp[3]>tp[4],'desk buttons to the right of the price bar, on its row '+str(tp))
        ok(not L['dpact'] and L['map'],t+' board has no I want this row; Map beside Spread')
        ok(max(L['w'])<(200 if phone else 240),t+' buttons only as wide as their words '+str(L['w']))
        # crossing want
        pg.click('.gpost .gpb.a');pg.wait_for_timeout(600);pg.fill('#pprice','265');pg.click('[data-go]');pg.wait_for_timeout(600)
        n=pg.evaluate("document.querySelectorAll('#intm .xsheet .xslist .xsr').length")
        ok(n>=2,t+' crossing want shows the sellers first (%d)'%n)
        before=pg.evaluate("JSON.parse(localStorage.getItem('ck-posts')||'[]').length")
        pg.click('[data-xswhy="Too far"]');pg.click('[data-xsgo]');pg.wait_for_timeout(1500)
        P=pg.evaluate("JSON.parse(localStorage.getItem('ck-posts')||'[]')[0]")
        ok(P and P['price']==265 and P.get('passed')==n and P.get('why')==['Too far'],t+' Just post my want posts it with the reasons '+str(P and [P['price'],P.get('passed'),P.get('why')]))
        pg.evaluate("document.getElementById('celeb')&&document.getElementById('celeb').remove()")
        ok(pg.evaluate("[...document.querySelectorAll('.dpb .dpme')].some(c=>/passed (on )?%d/.test(c.textContent))"%n),t+' the board row says passed on %d lower'%n)
        # a want under the sellers posts straight away
        pg.click('.gpost .gpb.a');pg.wait_for_timeout(600);pg.fill('#pprice','120');pg.click('[data-go]');pg.wait_for_timeout(1200)
        ok(not pg.evaluate("!!document.querySelector('#intm .xsheet')") and pg.evaluate("JSON.parse(localStorage.getItem('ck-posts')||'[]')[0].price")==120,t+' a want under the sellers posts straight away')
        pg.evaluate("document.getElementById('celeb')&&document.getElementById('celeb').remove()")
        # (Dec 23 20:20) raising that want's price to meet the sellers shows the Inquire card too; Inquire takes the old one off the board
        pid=pg.evaluate("JSON.parse(localStorage.getItem('ck-posts')||'[]')[0].id")
        pg.click('.dpb .dpme[aria-label^="Want at $120"]');pg.wait_for_timeout(2500)
        pg.evaluate("(()=>{const m=document.querySelector('[data-pa=more]');m&&m.click()})()");pg.wait_for_timeout(300)
        pg.click('[data-pa=edit]');pg.wait_for_timeout(1500)
        pg.fill('#pprice','266');pg.click('[data-go]');pg.wait_for_timeout(800)
        ok(pg.evaluate("document.querySelectorAll('#intm .xsheet .xslist .xsr').length")>=2,t+' an edited want that meets sellers shows the Inquire card')
        pg.click('[data-xsinq="0"]');pg.wait_for_timeout(600)
        ok(not pg.evaluate("id=>JSON.parse(localStorage.getItem('ck-posts')||'[]').some(p=>p.id===id)",pid) and pg.evaluate("id=>JSON.parse(localStorage.getItem('ck-holds')||'[]').some(h=>h.np.id===id&&h.np.price===266)",pid),t+' Inquire holds the edited want, off the board')
        pg.evaluate("localStorage.setItem('ck-holds','[]');document.querySelector('#intm').hidden=true");pg.goto(BASE+'#g-n64-413');pg.wait_for_timeout(2500)
        # inquire holds the want
        if phone:
            k0=pg.evaluate("JSON.parse(localStorage.getItem('ck-posts')||'[]').length")
            pg.click('.gpost .gpb.a');pg.wait_for_timeout(600);pg.fill('#pprice','270');pg.click('[data-go]');pg.wait_for_timeout(600)
            pg.click('[data-xsinq="0"]');pg.wait_for_timeout(600)
            H=pg.evaluate("JSON.parse(localStorage.getItem('ck-holds')||'[]')")
            ok(len(H)==1 and H[0]['np']['price']==270 and pg.evaluate("JSON.parse(localStorage.getItem('ck-posts')||'[]').length")==k0,'inquire holds the want, not posted')
            pg.click('[data-xschat]');pg.wait_for_timeout(1500)
            ok(pg.evaluate("!!document.querySelector('.thhold [data-hold=post]')"),'the chat shows the hold')
            pg.click('.thhold [data-hold=post]');pg.wait_for_timeout(800)
            ok(pg.evaluate("JSON.parse(localStorage.getItem('ck-posts')||'[]')[0].price")==270 and pg.evaluate("JSON.parse(localStorage.getItem('ck-holds')||'[]').length")==0,'Post it now posts the held want')
        print(t,'errs',[e for e in errs if 'ERR_FAILED' not in e][:3]);ok(not [e for e in errs if 'ERR_FAILED' not in e],t+' no errors')
        ctx.close()
print('FAILS',len(F),F)
