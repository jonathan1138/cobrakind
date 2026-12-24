# Dec 24: condition on its own line on every board row (own rows too); Holdings filters work together; the collection card's time frame drop-down
import os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=[]
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (True,False):
        ctx,pg,errs=page(br,ph,False,INIT);pg.goto(BASE+'#g-snes-431');pg.wait_for_timeout(2500)
        for c in ('1','-1'):
            pg.evaluate("c=>document.querySelector(`.ghead [data-c=\"${c}\"]`).click()",c);pg.wait_for_timeout(1500)
            R=pg.evaluate("[...document.querySelectorAll('.dpb:not(.rvb) .dpc[data-dpk]')].map(r=>[r.classList.contains('a'),r.classList.contains('dpme'),(r.querySelector('.dpcd')||{}).textContent||''])")
            if not R or any(not t for _,_,t in R) or any(a!=t.endswith('+' if ph else ' or better') for a,_,t in R):F.append(('cond',ph,c,R[:4]))
            if c=='1' and not any(m for _,m,_ in R):F.append(('no own row',ph))
        go(pg,'#baskets',2600);t=lambda:pg.evaluate("[document.querySelector('.bkdif').textContent,document.querySelector('.bkrng>span').textContent,location.hash]")
        a=t();f=pg.tap if ph else pg.click;f('.bkrng',position={'x':20,'y':8});pg.wait_for_timeout(400);f('.ckpick [data-v="1Y"]');pg.wait_for_timeout(900);b=t()
        if not(a[1]=='past month' and b[1]=='past year' and a[0]!=b[0] and b[2]=='#baskets'):F.append(('range',ph,a,b))
        if not ph:
            T=lambda:pg.evaluate("[...document.querySelectorAll('.bkrng')].map(l=>l.querySelector('span').textContent+l.querySelector('select').value)")
            pg.click('.bkhubh .bkrng');pg.wait_for_timeout(400);pg.screenshot(path='/tmp/ck_mystuff.png');pg.click('.ckpick [data-v="3M"]');pg.wait_for_timeout(900)
            if T()!=['past 3 months3M']*2 or t()[0]==b[0]:F.append(('heading range',T(),t()))
        if ph:
            pg.tap('.bka2v',position={'x':30,'y':12});pg.wait_for_timeout(1500)
            if t and pg.evaluate("location.hash")!='#basket-mystuff':F.append('card tap')
        else:
            go(pg,'#basket-mystuff',2200);pg.click('[data-pftdd]');pg.wait_for_timeout(400);n=lambda:pg.evaluate("document.querySelectorAll('.pftrow').length");x=lambda:pg.evaluate("Math.round(document.querySelector('.pftpop').getBoundingClientRect().right)")
            n0,x0=n(),x()
            for k in ('lot:in','pd:no'):pg.click(f'.pftpop [data-pftf="{k}"]');pg.wait_for_timeout(400)
            n1,x1=n(),x();ch=pg.evaluate("document.querySelectorAll('.pfton button').length");pg.click('[data-pftclr]');pg.wait_for_timeout(400)
            if not(0<n1<n0 and ch==2 and n()==n0 and x0==x1):F.append(('filters',n0,n1,n(),ch,x0,x1))
        F+=[e for e in errs if 'PAGEERR' in e];ctx.close()
print('FAILS',len(F),F)
