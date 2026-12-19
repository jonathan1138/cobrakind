# Dec 19 (JD): canceling your own post from its page takes you back to where you opened it (its market), not to My posts.
# Also pictures of the board and reviews names at 1227 (/tmp/simp/b20/names_*.png).
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (False,True):
        ctx,pg,errs=page(br,ph,True,INIT);gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1227,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#g-snes-431',3000)
        pg.evaluate("(()=>{const c=[...document.querySelectorAll('.hmbook .hmob .hmc.dpme')].find(x=>x.getBoundingClientRect().height>0);c.scrollIntoView({block:'center'})})()");pg.wait_for_timeout(500);y0=pg.evaluate('scrollY')
        pg.evaluate("(()=>{const c=[...document.querySelectorAll('.hmbook .hmob .hmc.dpme')].find(x=>x.getBoundingClientRect().height>0);c&&c.click()})()");pg.wait_for_timeout(2500)
        h1=pg.evaluate('location.hash')
        pg.evaluate("document.querySelector('#app [data-pa=more]').click()");pg.wait_for_timeout(400)
        pg.evaluate("document.querySelector('[data-pa=cancel]').click()");pg.wait_for_timeout(2500)
        h2=pg.evaluate('location.hash');n=pg.evaluate("JSON.parse(localStorage.getItem('ck-posts')||'[]').filter(p=>p.href==='#g-snes-431'&&p.side==='sell'&&!p.endTs).length")
        y1=pg.evaluate('scrollY');print('phone' if ph else 'desk',h1,'->',h2,'live posts left',n,'scroll',y0,'->',y1,'history back to',pg.evaluate('history.length'))
        if h2!='#g-snes-431' or n:F+=1
        go(pg,'#g-snes-431',2500)
        if not ph:
            pg.evaluate("(()=>{const e=document.querySelector('#app .hmbook');e&&e.scrollIntoView({block:'start'})})()");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/simp/b20/names_board.png',clip={'x':0,'y':60,'width':1227,'height':300})
            pg.evaluate("document.querySelector('#app .msr').click()");pg.wait_for_timeout(2000)
            pg.evaluate("(()=>{const e=document.querySelector('#app .hmbook');e&&e.scrollIntoView({block:'start'})})()");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/simp/b20/names_rv.png',clip={'x':0,'y':60,'width':1227,'height':300})
        F+=len([x for x in errs if 'ERR_FAILED' not in x]);ctx.close()
    br.close()
print('FAILS',F)
