import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
V=open('/home/claude/cobrakind/tools/mock/dec20hero/hero.js').read()
O='/tmp/mc/hero';os.makedirs(O,exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (False,True):
      for lt in (True,False):
        ctx,pg,errs=page(br,ph,lt,INIT);gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':int(os.environ.get('W',1290)),'height':760})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900)
        for t in ('markets','baskets','watchlist','messages'):
            go(pg,'#home',1000);go(pg,'#'+t,2500);r=pg.evaluate(V+f";heroMock('{t}')");pg.wait_for_timeout(500)
            pg.screenshot(path=f"{O}/{t}_{'p' if ph else 'd'}_{'l' if lt else 'k'}.png")
        print(ph,lt,[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
    br.close()
