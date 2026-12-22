exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,SEED+';'+IMG);pg.goto(BASE+'#markets');pg.wait_for_timeout(2000)
    pg.evaluate("location.hash='#games'")
    M="""()=>{const t=document.querySelector('body>#app .mptabs'),w=document.querySelector('body>#app .mpvw'),p=w&&w.parentElement,v=w&&w.querySelector('.mpvt');if(!t||!w)return null;const cs=getComputedStyle(p),ws=getComputedStyle(w),vs=getComputedStyle(v);
      return [Math.round((w.getBoundingClientRect().top-t.getBoundingClientRect().bottom)*10)/10,Math.round((v.querySelector('.cen').getBoundingClientRect().top-t.getBoundingClientRect().bottom)*10)/10,!!document.querySelector('body>#app .hotb.mpb.mppin'),cs.paddingTop,cs.marginTop,ws.marginTop,ws.top,ws.position,vs.marginTop,p.scrollTop,getComputedStyle(t).paddingBottom,getComputedStyle(t).marginBottom]}"""
    seen=set()
    for k in range(40):
        r=pg.evaluate(M)
        if r:seen.add(r[0])
        pg.wait_for_timeout(50)
    print('bar offsets seen while opening',seen);print('FAILS',0 if len(seen)==1 else 1)
    ctx.close();b.close()
