# Dec 24 (phone, Baskets): For sale lots, Want list lots, Selling and Wants fold on their own from their label, and stay folded
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=[]
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for lt in (False,True):
        ctx,pg,errs=page(br,True,lt,INIT);pg.goto(BASE+'#baskets');pg.wait_for_timeout(2600)
        Q="[...document.querySelectorAll('.bkg')].map(g=>[g.querySelector('[data-bkfold]').dataset.bkfold,[...g.children].filter(e=>!e.matches('.bklab')&&e.getClientRects().length).length])"
        S=lambda:dict(pg.evaluate(Q));a=S()
        pg.evaluate("document.querySelector('.bkc2').scrollIntoView();scrollBy(0,-70)");pg.wait_for_timeout(500);pg.screenshot(path=f'/tmp/ck_fold{int(lt)}a.png')
        if set(a)!={'g-lsale','g-lwant','g-isell','g-iwant'} or not all(a.values()):F.append(('start',a))
        for k in a:
            pg.tap(f'[data-bkfold={k}]');pg.wait_for_timeout(300);b=S()
            if b[k]!=0 or any(b[j]!=(0 if j=='g-isell' and k=='g-iwant' else a[j]) for j in a if j!=k):F.append((k,a,b))
            if k!='g-isell':pg.tap(f'[data-bkfold={k}]');pg.wait_for_timeout(300)
        go(pg,'#home',900);go(pg,'#baskets',2600);c=S()
        if c!={**a,'g-isell':0}:F.append(('kept',a,c))
        pg.evaluate("document.querySelector('.bkc2').scrollIntoView();scrollBy(0,-70)");pg.wait_for_timeout(500);pg.screenshot(path=f'/tmp/ck_fold{int(lt)}b.png')
        F+=[e for e in errs if 'PAGEERR' in e]
        if lt:pg.evaluate("document.querySelector('#bkex').scrollIntoView()");pg.wait_for_timeout(1200);pg.screenshot(path='/tmp/ck_ex.png')
        n=lambda:pg.evaluate("[...document.querySelectorAll('#bkex .bkexm')].filter(e=>e.getClientRects().length).length")
        n0=n();pg.evaluate("document.querySelector('[data-bkfold=ex]').scrollIntoView({block:'center'})");pg.wait_for_timeout(300);pg.tap('[data-bkfold=ex]');pg.wait_for_timeout(400)
        if not n0 or n():F.append(('explore',n0,n()))
        pg.screenshot(path=f'/tmp/ck_fold{int(lt)}c.png');ctx.close()
print('FAILS',len(F),F)
