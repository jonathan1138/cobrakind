# Dec 26 10:53: an empty board: dotted boxes and Help grow this market white (s1) inside, the board round them grey, no Map button; a board with posts keeps its Map
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
Q="()=>{const p=document.createElement('i');document.body.append(p);const col=t=>{p.style.color='var('+t+')';return getComputedStyle(p).color},w=col('--n-s1'),b=[...document.querySelectorAll('.book.gbk')].find(x=>x.offsetWidth&&!x.closest('[inert]')),bg=(e,q)=>getComputedStyle(e,q).backgroundColor;const o={card:bg(b),strip:bg(b.querySelector('.bkh'),'::before'),bg:col('--n-bg'),s2:col('--n-s2'),map:!!b.querySelector('.bkh .mapcta'),inner:[...b.querySelectorAll('.bkfirst,.bkgrow')].map(e=>bg(e)===w)};p.remove();return o}"
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,ph,'');pg.goto(BASE+'#pm-20');pg.wait_for_timeout(5000)
        for m in('light','dark'):
            pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",m);pg.wait_for_timeout(300);r=pg.evaluate(Q)
            if len(r['inner'])!=3 or False in r['inner'] or r['map'] or r['strip'] not in(r['bg'],r['s2']):F+=1;print('FAIL',ph,m,r)
            print(ph,m,r)
            pg.screenshot(path=f'/tmp/et_{int(ph)}_{m}.png')
        pg.goto(BASE+'#g-snes-431');pg.wait_for_timeout(3500)
        if not pg.evaluate("()=>[...document.querySelectorAll('.book [data-mapit]')].some(e=>e.offsetWidth&&!e.closest('[inert]'))"):F+=1;print('FAIL no map on a full board')
        F+=len([e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
print('FAILS',F)
