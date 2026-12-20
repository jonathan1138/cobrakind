import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
V=open('/home/claude/cobrakind/tools/mock/dec20mkg/variants.js').read()
os.makedirs('/tmp/mc/o',exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (True,False):
      for lt in (True,False):
        ctx,pg,errs=page(br,ph,lt,INIT);gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1227,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900)
        for pgname,h,click in (('ben','#u-ben-k','[data-mt=colls]'),('blot','#me-mycoll',None)):
          go(pg,h,2500)
          if click:pg.evaluate(f"document.querySelector('{click}').click()");pg.wait_for_timeout(900)
          for v in '0ABCD':
            pg.evaluate(V+f";mkgMock('{v}')");pg.wait_for_timeout(250)
            el=pg.locator('.pccard').first
            el.scroll_into_view_if_needed();pg.wait_for_timeout(150)
            el.screenshot(path=f"/tmp/mc/o/{pgname}_{v}_{'p' if ph else 'd'}_{'l' if lt else 'k'}.png")
        ctx.close()
    br.close()
