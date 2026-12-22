exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
import sys
RATE=float(sys.argv[1]) if len(sys.argv)>1 else 4
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#games',4000)
    pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})");pg.wait_for_timeout(600)
    cdp=ctx.new_cdp_session(pg);cdp.send('Emulation.setCPUThrottlingRate',{'rate':RATE})
    pg.evaluate("()=>{window.__lt=[];new PerformanceObserver(l=>l.getEntries().forEach(e=>__lt.push(Math.round(e.duration)))).observe({type:'longtask',buffered:false})}")
    X=sys.argv[2] if len(sys.argv)>2 else ''
    if X=='nothumb':pg.add_style_tag(content='.mppanel.mp-st .rthi{display:none!important}')
    if X=='noruler':pg.evaluate("window.mpRuler=function(){}")
    for tab in ['Stats','Trends','Stats','Trends','Stats','Trends']:
        t=pg.evaluate("""t=>new Promise(r=>{const b=[...document.querySelectorAll('.mptabs .pill')].find(x=>x.textContent.trim()===t);const t0=performance.now();window.__lt=[];b.click();
          const chk=()=>{const p=document.querySelector('body>#app .mppanel');if(p&&p.className.includes(t==='Trends'?'mp-st':t==='Recent'?'mp-rec':'mp-act'))requestAnimationFrame(()=>requestAnimationFrame(()=>r(Math.round(performance.now()-t0))));else setTimeout(chk,5)};chk()})""",tab)
        pg.wait_for_timeout(1500);print(f'{tab:8} paint {t}ms  longtasks {pg.evaluate("__lt")}')
    # ruler drag cost: scroll the bar programmatically 30 frames
    r=pg.evaluate("""()=>new Promise(res=>{const v=document.querySelector('body>#app .mpvt');let k=0,ts=[];const s0=v.scrollLeft;const f=t=>{ts.push(t);v.scrollLeft=s0+k*4;k++;if(k<40)requestAnimationFrame(f);else{const d=ts.slice(1).map((x,i)=>x-ts[i]);res([Math.round(Math.max(...d)),Math.round(d.reduce((a,b)=>a+b)/d.length)])}};requestAnimationFrame(f)})""")
    print('bar scroll frame max/avg ms',r)
    ctx.close();b.close()
