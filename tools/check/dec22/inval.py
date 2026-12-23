exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
import json,sys,collections
light='light' in sys.argv
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,False,light,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(1000);go(pg,'#games',3000)
    pg.evaluate("(()=>{const t=[...document.querySelectorAll('#app .mptabs button')].find(b=>/Recent/.test(b.textContent));t&&t.click()})()");pg.wait_for_timeout(4000)
    pg.mouse.move(640,500)
    b.start_tracing(page=pg,categories=['devtools.timeline','disabled-by-default-devtools.timeline.invalidationTracking','disabled-by-default-devtools.timeline'])
    for i in range(40):pg.mouse.wheel(0,90);pg.wait_for_timeout(30)
    pg.wait_for_timeout(400)
    ev=json.loads(b.stop_tracing())['traceEvents']
    C=collections.Counter()
    for e in ev:
        n=e.get('name','')
        if 'Invalidation' in n or n in('ScheduleStyleRecalculation',):
            d=(e.get('args') or {}).get('data') or {}
            k=(n,d.get('reason') or d.get('changedClass') or d.get('changedAttribute') or d.get('changedPseudo') or d.get('invalidationSet','')[:0],str(d.get('nodeName',''))[:50],str(d.get('stackTrace',[{}])[0].get('functionName','') if d.get('stackTrace') else ''))
            C[k]+=1
    for k,v in C.most_common(30):print(v,k)
    ctx.close();b.close()
