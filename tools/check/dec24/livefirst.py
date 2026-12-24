# Dec 24: on every Markets tab the groups with a live market come before the ones without; Collectibles starts games, cards, Funko, Toys
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=[]
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (False,True):
        ctx,pg,errs=page(br,ph,True,INIT);pg.goto(BASE+'#m-items');pg.wait_for_timeout(2500);pg.screenshot(path=f'/tmp/ck_live{int(ph)}.png',full_page=not ph)
        for t in pg.evaluate("[...new Set([...document.querySelectorAll('[data-mpv]')].map(b=>b.dataset.mpv))]"):
            if t=='live':continue
            go(pg,'#m-'+t,1200)
            for S in pg.evaluate("[...document.querySelectorAll('.hubcard .cats-sec')].map(s=>[...s.querySelectorAll('.gpanel')].map(p=>[p.querySelector('.gname b').textContent,!!p.querySelector('.cat.on:not(.cm)')]))"):
                if not ph:print(t,S)
                L=[x[1] for x in S]
                if L!=sorted(L,reverse=True):F.append((ph,t,S))
                if t=='items' and [x[0] for x in S][:4]!=['Video games and gaming','Trading cards','Funko','Toys']:F.append(('order',S))
        F+=[e for e in errs if 'PAGEERR' in e];ctx.close()
print('FAILS',len(F),F)
