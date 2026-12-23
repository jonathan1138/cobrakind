exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
import json,sys
url=sys.argv[1] if len(sys.argv)>1 else '#home'
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,False,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(1000);go(pg,url,3000)
    pg.evaluate("(()=>{const t=[...document.querySelectorAll('#app .mptabs button,#app .mptabs a')].find(b=>/Recent/.test(b.textContent));t&&t.click()})()");pg.wait_for_timeout(2500)
    if len(sys.argv)>2:pg.add_style_tag(content=sys.argv[2]);pg.wait_for_timeout(300)
    cdp=ctx.new_cdp_session(pg);cdp.send('Profiler.enable');cdp.send('Profiler.setSamplingInterval',{'interval':200});cdp.send('Profiler.start')
    pg.evaluate("()=>{window.__F=[];let l=performance.now();const f=t=>{__F.push(t-l);l=t;if(__F.length<400)requestAnimationFrame(f)};requestAnimationFrame(f)}")
    pg.mouse.move(640,500)
    for i in range(40):pg.mouse.wheel(0,90);pg.wait_for_timeout(30)
    for i in range(20):pg.mouse.wheel(0,-90);pg.wait_for_timeout(30)
    pg.wait_for_timeout(600)
    prof=cdp.send('Profiler.stop')['profile']
    F=pg.evaluate('__F');F=F[1:]
    print('frames',len(F),'>20ms',sum(1 for x in F if x>20),'>34ms',sum(1 for x in F if x>34),'max',round(max(F)))
    nodes={n['id']:n for n in prof['nodes']};self_t={}
    dt=prof['timeDeltas'];samples=prof['samples']
    for s,d in zip(samples,dt):
        n=nodes[s];cf=n['callFrame'];k=(cf['functionName'] or '(anon)')+':'+str(cf['lineNumber'])
        self_t[k]=self_t.get(k,0)+d
    tot=sum(self_t.values())
    for k,v in sorted(self_t.items(),key=lambda x:-x[1])[:12]:print(round(v/1000,1),'ms',k)
    par={}
    for n in prof['nodes']:
        for c in n.get('children',[]):par[c]=n['id']
    agg={}
    for s_,d in zip(samples,dt):
        n=nodes[s_]
        if n['callFrame']['functionName'] in ('getBoundingClientRect','querySelectorAll','(program)'):
            ch=[];p=par.get(s_)
            while p and len(ch)<4:
                cf=nodes[p]['callFrame'];ch.append((cf['functionName'] or 'anon')+':'+str(cf['lineNumber']));p=par.get(p)
            k=n['callFrame']['functionName']+' <- '+' <- '.join(ch);agg[k]=agg.get(k,0)+d
    for k,v in sorted(agg.items(),key=lambda x:-x[1])[:12]:print(round(v/1000,1),'ms',k)
    # perf metrics
    ctx.close();b.close()
