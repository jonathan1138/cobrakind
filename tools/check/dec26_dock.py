# Dec 26 10:30: the item board docks on the header's line (0 to under 1px below), several items, both modes, after a hard scroll too
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
G="()=>{const h=document.querySelector('body>header').getBoundingClientRect().bottom,e=[...document.querySelectorAll('.book.gbk')].find(x=>x.offsetWidth&&!x.closest('[inert]'));return +(e.getBoundingClientRect().top-h).toFixed(2)}"
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(br,True,True,'');pg.goto(BASE+'#home');pg.wait_for_timeout(3000)
    for k,h in enumerate(('#g-snes-431','#g-n64-420','#pm-1062','#pkmn-base1-4','#fk-1','#arc-pacman')):
        go(pg,h,3500);pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",'dark' if k%2 else 'light')
        pg.evaluate("scrollTo(0,300)");pg.wait_for_timeout(1000);a=pg.evaluate(G);pg.screenshot(path=f'/tmp/dk_{k}.png')
        pg.evaluate("scrollBy(0,20)");pg.wait_for_timeout(1200);b=pg.evaluate(G)
        if not(-.51<=a<1 and -.51<=b<1):F+=1;print('FAIL',h,a,b)
    e=[e for e in errs if 'ERR_FAILED' not in e]
    if e:F+=1;print('FAIL',e)
print('FAILS',F)
