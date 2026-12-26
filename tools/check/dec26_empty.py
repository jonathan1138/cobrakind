# Dec 26 10:43: an empty board is white (s1) all through: card, heading strip, dotted boxes, Help grow this market; a full board isn't touched
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
Q="()=>{const p=document.createElement('i');p.style.color='var(--n-s1)';document.body.append(p);const w=getComputedStyle(p).color;p.remove();const b=[...document.querySelectorAll('.book.gbk')].find(x=>x.offsetWidth&&!x.closest('[inert]')),g=(e,q)=>e?getComputedStyle(e,q).backgroundColor===w:null;return [g(b),g(b.querySelector('.bkh'),'::before'),...[...b.querySelectorAll('.bkfirst,.bkgrow')].map(e=>g(e))]}"
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,ph,'');pg.goto(BASE+'#pm-20');pg.wait_for_timeout(5000)
        for m in('light','dark'):
            pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",m);pg.wait_for_timeout(300);r=pg.evaluate(Q)
            if len(r)!=5 or False in r:F+=1;print('FAIL',ph,m,r)
            pg.screenshot(path=f'/tmp/et_{int(ph)}_{m}.png')
        F+=len([e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
print('FAILS',F)
