# How long each common tap takes to show its result, at 4x slower CPU (a budget phone): python3 tools/perf/taps.py [index.html to test]
# ms = from the tap to the next painted frame after the work; free = the longest freeze in the 800 ms after it
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
import sys
FILE=sys.argv[1] if len(sys.argv)>1 else ''
TAPS=[('g-snes-431','condition','[data-c]:not(.on),[data-cond]:not(.on)'),('g-snes-431','reviews tab','a[href$="-reviews"],[data-mode="ratings"]'),
 ('g-snes-431','post a want','[data-act="a"]'),('g-snes-431','sell','[data-act="b"]'),('g-snes-431','basket','[data-bkadd],[data-addbk],.bkbtn'),
 ('g-snes-431','board row','.bk [data-row],.lv,.bkr'),('home','menu','#menub,.menub,header button[aria-label*="enu"]'),('home','market picker','#mkp,.mkpb,header [aria-haspopup]'),
 ('games','market picker','#mkp,.mkpb,header [aria-haspopup]'),('basket','add items','[data-addit],[data-additems],[data-add]'),('messages','a chat','a[href^="#messages-"],[data-th]'),
 ('watchlist','a row','#app a[href^="#g-"],#app a[href^="#pm-"]'),('blotter','a row','#app [data-post],#app [data-edit]'),('collections','a collection','#app a[href^="#coll"],#app [data-coll]')]
JS="""async sel=>{const el=[...document.querySelectorAll(sel)].find(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&getComputedStyle(e).visibility!=='hidden'});if(!el)return null;
 el.scrollIntoView({block:'center'});await new Promise(r=>setTimeout(r,500));const L=[];const o=new PerformanceObserver(l=>l.getEntries().forEach(e=>L.push(Math.round(e.duration))));o.observe({type:'longtask'});
 const t=performance.now();el.click();await new Promise(r=>requestAnimationFrame(()=>setTimeout(r)));const T=Math.round(performance.now()-t);await new Promise(r=>setTimeout(r,800));o.disconnect();
 return [T,Math.max(0,...L),(el.getAttribute('aria-label')||el.textContent||'').trim().replace(/\\s+/g,' ').slice(0,30)]}"""
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for h,name,sel in TAPS:
        ctx,pg,e=page(br,True,True,INIT)
        if FILE:T=open(FILE).read();pg.route(BASE,lambda r:r.fulfill(status=200,body=T,headers={'content-type':'text/html'}))
        c=ctx.new_cdp_session(pg);pg.goto(BASE+'#'+h);pg.wait_for_timeout(4000);c.send('Emulation.setCPUThrottlingRate',{'rate':4});pg.wait_for_timeout(500)
        r=pg.evaluate(JS,sel);print(h.ljust(14),name.ljust(16),'not found' if r is None else f'{r[0]:5} ms  freeze {r[1]:5}  "{r[2]}"',flush=True);ctx.close()
