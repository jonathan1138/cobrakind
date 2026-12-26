# What one page spends its time on: prof.py ROUTE [open|idle|scroll] [index.html to test]  (slow phone, 4x). Self time by function, and style/layout/paint totals
import sys,json,collections,re
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
import harness
H=sys.argv[1];W=sys.argv[2] if len(sys.argv)>2 else 'open';F=sys.argv[3] if len(sys.argv)>3 else None
def met(c):return {m['name']:m['value'] for m in c.send('Performance.getMetrics')['metrics']}
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);ctx,pg,errs=page(br,True,True,INIT)
    import io
    from PIL import Image
    o=io.BytesIO();Image.new('RGB',(180,240),(120,130,150)).save(o,'JPEG');JP=o.getvalue()
    ctx.route(re.compile(r'https://.*(webp|jpg|png)'),lambda r:r.fulfill(status=200,content_type='image/jpeg',body=JP))
    if F:ctx.route(re.compile(r'ck\.test/index\.html'),lambda r:r.fulfill(status=200,content_type='text/html',body=open(F).read()))
    pg.set_viewport_size({'width':420,'height':844});c=ctx.new_cdp_session(pg);c.send('Performance.enable');c.send('Profiler.enable');c.send('Profiler.setSamplingInterval',{'interval':300});c.send('Emulation.setCPUThrottlingRate',{'rate':4})
    pg.goto(BASE+'#home');pg.wait_for_timeout(4000)
    if W!='open':pg.evaluate("h=>{location.hash=h}",H);pg.wait_for_timeout(5000)
    a=met(c);c.send('Profiler.start')
    if W=='open':pg.evaluate("h=>{location.hash=h}",H);pg.wait_for_timeout(3000)
    elif W=='idle':pg.wait_for_timeout(2000)
    else:pg.evaluate("()=>new Promise(d=>{let n=0;const f=()=>{scrollBy(0,45);++n<70?requestAnimationFrame(f):d()};f()})")
    p=c.send('Profiler.stop')['profile'];b=met(c)
    print({k:round((b[k]-a[k])*1000) for k in('TaskDuration','ScriptDuration','RecalcStyleDuration','LayoutDuration')},{k:b[k]-a[k] for k in('RecalcStyleCount','LayoutCount')})
    N={n['id']:n for n in p['nodes']};S=collections.Counter()
    for i,d in zip(p['samples'],p['timeDeltas']):S[i]+=d
    par={ch:n['id'] for n in p['nodes'] for ch in n.get('children',[])}
    T=collections.Counter()
    for i,d in S.items():
        f=N[i]['callFrame']
        if f['lineNumber']<0 and i in par:
            g=N[par[i]]['callFrame'];T[f"{f['functionName']} < {g['functionName'] or '(anon)'}:{g['lineNumber']+1}:{g['columnNumber']}"]+=d;continue
        T[f"{f['functionName'] or '(anon)'}:{f['lineNumber']+1}:{f['columnNumber']}"]+=d
    for k,v in T.most_common(22):print(round(v/1000),k)
