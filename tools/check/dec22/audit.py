# Performance audit (JD, Dec 22): per page on a phone (4x slower CPU): time to draw, heap, DOM size, listeners, work while idle,
# pictures (count, decoded pixels, oversized), and the cost of scrolling. Prints one line per page; JSON to /tmp/audit_<tag>.json
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
import sys,json
TAG=sys.argv[1] if len(sys.argv)>1 else 'base'
R=['#welcome','#home','#m-vehicles','#games','#pinball','#pokemon','#g-snes-1674','#pm-2684','#collections','#basket-mystuff','#watchlist','#messages','#messages-102','#me-posts','#search']
IMGS="""()=>{const L=[...document.querySelectorAll('img')];let px=0,big=0,vis=0,lz=0,dec=0;for(const i of L){if(i.closest('.ulapp'))continue;const r=i.getBoundingClientRect();const w=i.naturalWidth,h=i.naturalHeight;if(w){px+=w*h;dec++}
 if(r.width&&w>r.width*devicePixelRatio*1.6&&h>r.height*devicePixelRatio*1.6)big++;if(r.bottom>0&&r.top<innerHeight)vis++;if(i.hasAttribute('data-src'))lz++}
 const svg=document.querySelectorAll('svg').length;return {img:L.length,decoded:dec,mpx:+(px/1e6).toFixed(1),oversize:big,vis,waiting:lz,svg}}"""
def met(cdp):
    m={x['name']:x['value'] for x in cdp.send('Performance.getMetrics')['metrics']}
    return m
out={}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--enable-precise-memory-info','--js-flags=--expose-gc'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg);cdp.send('Performance.enable')
    pg.goto(BASE+'#home');pg.wait_for_timeout(2500)
    cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
    for r in R:
        pg.evaluate("()=>{window.__lt=[];try{new PerformanceObserver(l=>l.getEntries().forEach(e=>__lt.push(Math.round(e.duration)))).observe({type:'longtask'})}catch(e){}}")
        t=pg.evaluate("""h=>new Promise(res=>{const t0=performance.now();const done=()=>{removeEventListener('ck:routed',done);requestAnimationFrame(()=>requestAnimationFrame(()=>res(Math.round(performance.now()-t0))))};addEventListener('ck:routed',done);location.hash=h;setTimeout(()=>res(-1),15000)})""",r)
        pg.wait_for_timeout(2500)
        try:pg.evaluate("gc&&gc()")
        except Exception:pass
        m0=met(cdp);pg.wait_for_timeout(3000);m1=met(cdp)
        idle=round((m1['TaskDuration']-m0['TaskDuration'])*1000)
        # scroll cost: 30 frames of the page (or the docked sheet list)
        sc=pg.evaluate("""()=>new Promise(res=>{const sh=document.querySelector('.pfw>.pfh.mppin>.pfscroll,#band .hotb.mpb.mppin>.mppanel');const el=document.scrollingElement;let k=0,ts=[];const f=t=>{ts.push(t);if(k<15)el.scrollTop+=40;else if(sh)sh.scrollTop+=40;k++;if(k<30)requestAnimationFrame(f);else{const d=ts.slice(1).map((x,i)=>x-ts[i]);res([Math.round(Math.max(...d)),+(d.reduce((a,b)=>a+b)/d.length).toFixed(1)])}};requestAnimationFrame(f)})""")
        m2=met(cdp)
        im=pg.evaluate(IMGS)
        row={'draw':t,'lt':pg.evaluate("__lt.slice(0,6)"),'heapMB':round(m2['JSHeapUsedSize']/1e6,1),'nodes':int(m2['Nodes']),'docs':int(m2['Documents']),'listeners':int(m2['JSEventListeners']),'idleMs3s':idle,'scrollFrame':sc,**im}
        out[r]=row;print(f"{r:16} draw {t:5}ms heap {row['heapMB']:6}MB nodes {row['nodes']:6} lis {row['listeners']:5} idle {idle:4}ms/3s scroll {sc} img {im['img']}/{im['decoded']} {im['mpx']}Mpx big {im['oversize']} svg {im['svg']} lt {row['lt']}",flush=True)
        pg.evaluate("scrollTo(0,0)")
    print('errs',[e for e in errs if 'ERR_FAILED' not in e][:5]);ctx.close();b.close()
json.dump(out,open(f'/tmp/audit_{TAG}.json','w'),indent=1)
