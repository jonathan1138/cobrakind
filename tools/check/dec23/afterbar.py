exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,SEED+';'+IMG+W);pg.goto(BASE+'#games');pg.wait_for_timeout(3000)
    for t in ['rec','act','lots','rv','st']:
        pg.evaluate("t=>document.querySelector('.mptabs [data-mpt=\"'+t+'\"]').click()",t);pg.wait_for_timeout(1300)
        print(t,pg.evaluate("""()=>{const p=document.querySelector('.hotb.mpb>.mppanel'),b=p.querySelector(':scope>.mpvw,:scope>.mptf,:scope>.mprvsw,:scope>.mplots>.mplbar');const br=b.getBoundingClientRect();
         const line=b.matches('.mpvw')?br.bottom:br.bottom+parseFloat(getComputedStyle(b,'::after').bottom==='auto'?0:-parseFloat(getComputedStyle(b,'::after').bottom));
         let n=b.nextElementSibling;while(n&&!n.getBoundingClientRect().height)n=n.nextElementSibling;const f=n.querySelector('button,b,h3,a,div,p')||n;return [n.className.split(' ')[0],Math.round(n.getBoundingClientRect().top-line)]}"""))
    pg.evaluate("t=>document.querySelector('.mptabs [data-mpt=\"'+t+'\"]').click()",'rv');pg.wait_for_timeout(1300)
    r=pg.evaluate("()=>document.querySelector('.mptabs').getBoundingClientRect().top");pg.screenshot(path='/tmp/rv.png',clip={'x':0,'y':r,'width':420,'height':260})
