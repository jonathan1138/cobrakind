# CSS selector cost during a Recent scroll (Chrome's selector stats), top selectors by time
exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
import json,sys,collections
light='light' in sys.argv;url=[a for a in sys.argv[1:] if a.startswith('#')] or ['#games']
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,False,light,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(1000);go(pg,url[0],3000)
    if 'recent' in sys.argv:pg.evaluate("(()=>{const t=[...document.querySelectorAll('.mptabs button')].find(b=>/Recent/.test(b.textContent));t&&t.click()})()");pg.wait_for_timeout(3500)
    pg.mouse.move(640,500)
    b.start_tracing(page=pg,categories=['devtools.timeline','disabled-by-default-devtools.timeline','disabled-by-default-blink.debug'])
    for i in range(40):pg.mouse.wheel(0,90);pg.wait_for_timeout(30)
    pg.wait_for_timeout(400)
    ev=json.loads(b.stop_tracing())['traceEvents']
    sh=collections.Counter((e.get('name'),e.get('ph'),tuple(sorted((e.get('args') or {}).keys()))) for e in ev if 'elector' in e.get('name',''))
    print(sh.most_common(10))
    T=collections.Counter();A=collections.Counter();Mt=collections.Counter();rec=0
    for e in ev:
        if e.get('name')=='SelectorStats':
            ss=e['args'].get('selector_stats') or e['args'].get('data',{}).get('selector_stats') or {}
            if not ss:continue
            for s in ss['selector_timings']:
                k=s['selector'];T[k]+=s['elapsed (us)'];A[k]+=s['match_attempts'];Mt[k]+=s['match_count']
        if e.get('name')=='Document::recalcStyle' and 'dur' in e:rec+=e['dur']
    print('recalc ms',round(rec/1000,1),'selector total ms',round(sum(T.values())/1000,1),'selectors',len(T))
    mx=max(A.values());U=[k for k in A if A[k]>=mx*0.45]
    print('max attempts',mx,'near-universal selectors',len(U),'their ms',round(sum(T[k] for k in U)/1000,1))
    json.dump({'T':T,'A':A},open('/tmp/selstats.json','w'))
    for k,v in T.most_common(40):print(round(v/1000,2),'ms',A[k],'att',Mt[k],'match',k[:150])
    ctx.close();b.close()
