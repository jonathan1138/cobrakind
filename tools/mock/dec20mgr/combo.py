import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
V=open('/home/claude/cobrakind/tools/mock/dec20mgr/combo.js').read()
O='/tmp/mc/cb';os.makedirs(O,exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for lt in (True,False):
        ctx,pg,errs=page(br,False,lt,INIT);gfonts.use(pg);pg.set_viewport_size({'width':1290,'height':1100})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900)
        for v in ('sale','coll','want'):
            go(pg,'#home',1000);go(pg,'#baskets',2500);print(pg.evaluate(V+f";comboMock('{v}')"));pg.wait_for_timeout(500)
            pg.evaluate("document.querySelector('.bkrow3').scrollIntoView()");pg.evaluate("scrollBy(0,-90)");pg.wait_for_timeout(300)
            pg.screenshot(path=f"{O}/{v}_{'l' if lt else 'k'}.png")
            if v=='sale':print(pg.evaluate("[...document.querySelectorAll('.bkrow3 .bkmh2 h2')].filter(h=>h.offsetParent).map(h=>{const r=h.getBoundingClientRect(),c=getComputedStyle(h);return [h.textContent,Math.round(r.top),c.fontSize,c.fontFamily.slice(0,14),c.fontWeight]})"))
        print(lt,[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
    br.close()
