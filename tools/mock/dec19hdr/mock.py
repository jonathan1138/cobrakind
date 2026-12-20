import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
V=open('/tmp/mk/variants.js').read()
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (False,True):
      for lt in (True,False):
        ctx,pg,errs=page(br,ph,lt,INIT);gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1440,'height':560})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#baskets',3000)
        for v in 'ABCD':
            pg.evaluate('(()=>{'+V+f";mockHead('{v}')"+'})()');pg.wait_for_timeout(400)
            pg.screenshot(path=f"/tmp/mk/{v}_{'p' if ph else 'd'}_{'l' if lt else 'k'}.png")
        ctx.close()
    br.close()
