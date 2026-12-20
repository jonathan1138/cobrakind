import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
V=open('/home/claude/cobrakind/tools/mock/dec20pf/variants.js').read()
O='/tmp/mc/pf';os.makedirs(O,exist_ok=True);W=int(os.environ.get('W',1290))
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for lt in (True,False):
        ctx,pg,errs=page(br,False,lt,INIT);gfonts.use(pg);pg.set_viewport_size({'width':W,'height':2300})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900)
        for v in ('P0','P1','P2'):
            go(pg,'#home',1200);go(pg,'#basket-mystuff',2500)
            if v!='P0':print(pg.evaluate(V+f";pfMock('{v}')"))
            pg.wait_for_timeout(500);pg.screenshot(path=f"{O}/{v}_{W}_{'l' if lt else 'k'}.png")
        print(lt,[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
    br.close()
