exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
import json,sys,collections
url=sys.argv[1] if len(sys.argv)>1 else '#games'
css=sys.argv[2] if len(sys.argv)>2 else ''
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,False,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(1000);go(pg,url,3000)
    pg.evaluate("(()=>{const t=[...document.querySelectorAll('#app .mptabs button,#app .mptabs a')].find(b=>/Recent/.test(b.textContent));t&&t.click()})()");pg.wait_for_timeout(3000)
    if css:pg.add_style_tag(content=css);pg.wait_for_timeout(300)
    pg.mouse.move(640,500)
    b.start_tracing(page=pg,categories=['devtools.timeline','disabled-by-default-devtools.timeline','blink','cc','gpu','viz'])
    for i in range(40):pg.mouse.wheel(0,90);pg.wait_for_timeout(30)
    pg.wait_for_timeout(400)
    data=b.stop_tracing()
    ev=json.loads(data)['traceEvents']
    tot=collections.Counter();cnt=collections.Counter()
    for e in ev:
        if e.get('ph')=='X' and 'dur' in e:
            tot[e['name']]+=e['dur'];cnt[e['name']]+=1
    for k,v in tot.most_common(400):print(round(v/1000,1),'ms',cnt[k],k)
    ctx.close();b.close()
