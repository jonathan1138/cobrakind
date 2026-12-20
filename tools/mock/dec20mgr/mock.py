import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
V=open('/home/claude/cobrakind/tools/mock/dec20mgr/mgr.js').read()
O='/tmp/mc/mgr';os.makedirs(O,exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for lt in (True,False):
        ctx,pg,errs=page(br,False,lt,INIT);gfonts.use(pg);pg.set_viewport_size({'width':1290,'height':1300})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900)
        for v in 'ABC':
            go(pg,'#home',1000);go(pg,'#baskets',2500);print(pg.evaluate(V+f";mgrMock('{v}')"));pg.wait_for_timeout(500)
            pg.screenshot(path=f"{O}/{v}_{'l' if lt else 'k'}.png")
        print(lt,[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
    br.close()
