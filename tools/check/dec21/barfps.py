exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#games',4000)
    pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})");pg.wait_for_timeout(4000)
    cdp=ctx.new_cdp_session(pg);cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
    for run in range(3):
      r=pg.evaluate("""()=>new Promise(res=>{const v=document.querySelector('body>#app .mpvt');let k=0,ts=[];const s0=v.scrollLeft;const f=t=>{ts.push(t);v.scrollLeft=s0+(k%20<10?k%20:20-k%20)*5;k++;if(k<60)requestAnimationFrame(f);else{const d=ts.slice(1).map((x,i)=>x-ts[i]).sort((a,b)=>a-b);res([Math.round(d[d.length-1]),Math.round(d[Math.floor(d.length*.9)]),Math.round(d[Math.floor(d.length/2)])])}};requestAnimationFrame(f)})""")
      print('bar drag frames max/p90/median ms',r);pg.wait_for_timeout(1500)
    ctx.close();b.close()
