# (Dec 21) JD: "there is a drag on the app". Phone size, CPU slowed 4x. For each tab: time from tap to the new page painted,
# plus script / style / layout time (CDP Performance metrics) and long tasks. Then 5 s idle: how much CPU the app burns doing nothing.
import sys,json,time
src=open('/home/claude/cobrakind/tools/check/dec21/picfill.py').read()
exec(src.split('\nINIT=')[0])
INIT="Object.defineProperty(window,'CK_IMG',{value:{base:'http://ck.test/testimg'},writable:false,configurable:false});try{localStorage.removeItem('ck-imgp');localStorage.setItem('ck-trades',%s);localStorage.setItem('ck-posts',%s);localStorage.setItem('ck-watch',%s)}catch(e){}"%tuple(json.dumps(json.dumps(x)) for x in (trades,posts,watch))
LT="window.__lt=[];try{new PerformanceObserver(l=>{for(const e of l.getEntries())window.__lt.push([Math.round(e.startTime),Math.round(e.duration)])}).observe({type:'longtask',buffered:true})}catch(e){}"
THR=float(sys.argv[1]) if len(sys.argv)>1 else 4
def M(cdp):
    m={x['name']:x['value'] for x in cdp.send('Performance.getMetrics')['metrics']}
    return {k:m.get(k,0) for k in ('ScriptDuration','RecalcStyleDuration','LayoutDuration','TaskDuration','RecalcStyleCount','LayoutCount','Nodes','JSHeapUsedSize')}
TABS=[('Markets','#m-items'),('Search','#search'),('Baskets','#baskets'),('Watchlist','#watchlist'),('Messages','#messages'),('Blotter','#me-posts'),('All my stuff','#basket-mystuff'),('Item page','#pm-760-market'),('Home','#home')]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+INIT+';'+LT)
    cdp=ctx.new_cdp_session(pg);cdp.send('Performance.enable')
    pg.goto(BASE+'#home');pg.wait_for_timeout(2500)
    cdp.send('Emulation.setCPUThrottlingRate',{'rate':THR})
    rows=[]
    for rnd in range(2):
        for name,h in TABS:
            a=M(cdp);pg.evaluate("window.__lt=[]")
            t=pg.evaluate("""h=>new Promise(r=>{const t0=performance.now();let done=false;const app=document.getElementById('app');
              const fin=()=>{if(done)return;done=true;requestAnimationFrame(()=>requestAnimationFrame(()=>r(Math.round(performance.now()-t0))))};
              const mo=new MutationObserver(()=>{clearTimeout(window.__q);window.__q=setTimeout(()=>{mo.disconnect();fin()},120)});mo.observe(document.body,{childList:true,subtree:true});
              location.hash=h;setTimeout(()=>{mo.disconnect();fin()},8000)})""",h)
            pg.wait_for_timeout(300)
            z=M(cdp);lt=pg.evaluate("window.__lt")
            d={k:round((z[k]-a[k])*1000) for k in ('ScriptDuration','RecalcStyleDuration','LayoutDuration','TaskDuration')}
            if rnd==1:rows.append((name,t-120,d,z['RecalcStyleCount']-a['RecalcStyleCount'],z['LayoutCount']-a['LayoutCount'],len(lt),max([x[1] for x in lt] or [0]),int(z['Nodes'])))
    print(f"CPU slowed {THR}x. second visit to each tab (first visit warms caches)")
    print(f"{'tab':14} {'shown ms':>8} {'script':>7} {'style':>6} {'layout':>6} {'task':>6} {'#style':>6} {'#lay':>5} {'long':>4} {'maxlong':>7} {'nodes':>6}")
    for r in rows:print(f"{r[0]:14} {r[1]:8} {r[2]['ScriptDuration']:7} {r[2]['RecalcStyleDuration']:6} {r[2]['LayoutDuration']:6} {r[2]['TaskDuration']:6} {r[3]:6} {r[4]:5} {r[5]:4} {r[6]:7} {r[7]:6}")
    for name,h in [('Home idle','#home'),('All my stuff idle','#basket-mystuff'),('Messages idle','#messages')]:
        pg.evaluate("h=>location.hash=h",h);pg.wait_for_timeout(2500)
        a=M(cdp);pg.wait_for_timeout(5000);z=M(cdp)
        print(f"{name:18} 5 s idle: task {round((z['TaskDuration']-a['TaskDuration'])*1000)} ms, script {round((z['ScriptDuration']-a['ScriptDuration'])*1000)} ms, style {round((z['RecalcStyleDuration']-a['RecalcStyleDuration'])*1000)} ms ({int(z['RecalcStyleCount']-a['RecalcStyleCount'])}x), layout {int(z['LayoutCount']-a['LayoutCount'])}x")
    print('errors',errs)
    ctx.close();b.close()
