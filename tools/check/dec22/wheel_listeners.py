exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,False,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#games',3000)
    cdp=ctx.new_cdp_session(pg)
    def wl():
        d=cdp.send('Runtime.evaluate',{'expression':'window'})['result']['objectId'];L=cdp.send('DOMDebugger.getEventListeners',{'objectId':d})['listeners']
        d2=cdp.send('Runtime.evaluate',{'expression':'document'})['result']['objectId'];L2=cdp.send('DOMDebugger.getEventListeners',{'objectId':d2})['listeners']
        return [(x['type'],x['passive']) for x in L+L2 if x['type'] in ('wheel','mousewheel','touchmove')]
    print('closed',wl())
    pg.evaluate("document.querySelector('.deal.aggdeal button.a').click()");pg.wait_for_timeout(600)  # (Dec 23) desktop boards have no corner post buttons now: the page's own (hidden) one opens the same sheet
    print('after share click',wl(),pg.evaluate("(()=>{const m=document.getElementById('intm');return m&&!m.hidden})()"))
    pg.mouse.move(20,450);pg.mouse.wheel(0,300);pg.wait_for_timeout(400);print('scrollY with panel',pg.evaluate('scrollY'))
    pg.keyboard.press('Escape');pg.wait_for_timeout(600);print('after close',wl())
    print([e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close();b.close()
