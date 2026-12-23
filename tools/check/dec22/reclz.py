exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,False,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#games',3000)
    pg.evaluate("(()=>{const t=[...document.querySelectorAll('#app .mptabs button,#app .mptabs a')].find(b=>/Recent/.test(b.textContent));t&&t.click()})()");pg.wait_for_timeout(2500)
    import sys
    if len(sys.argv)>1:pg.add_style_tag(content=sys.argv[1])
    J="(()=>{const R=[...document.querySelectorAll('#app .mprec .bkexr')].map(r=>{const b=r.getBoundingClientRect();const im=[...r.querySelectorAll('img.rimg')];return [Math.round(b.top),im.length,im.filter(i=>i.getAttribute('src')).length,im.filter(i=>i.hasAttribute('data-src')).length]});return R})()"
    print(pg.evaluate(J))
    for y in (1500,3000,4500):
        pg.evaluate(f'scrollTo(0,{y})');pg.wait_for_timeout(1500)
    print(pg.evaluate(J))
    ctx.close();b.close()
