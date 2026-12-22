# Trends thumbnails on a slow image host: pick a few trends, land on Best deals, scroll down, see which rows still have no picture
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
import sys
SLOW="""(()=>{const d=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{get(){return d.get.call(this)},set(v){if(/testimg/.test(v)){window.__imgN=(window.__imgN||0)+1;setTimeout(()=>d.set.call(this,v),1500)}else d.set.call(this,v)},configurable:true})})();"""
ST="""()=>[...document.querySelectorAll('body>#app .mppanel.mp-st .hrow')].slice(0,12).map((r,i)=>{const p=r.querySelector('.rthi'),im=p&&p.querySelector('img');const y=Math.round(r.getBoundingClientRect().top);
 return (i+1)+'@'+y+':'+(!p?'none':p.hasAttribute('data-lth')?'PLACEHOLDER':!im?'drawn':im.hasAttribute('data-src')?'WAITING':!im.complete?'loading':im.naturalWidth?'ok':'broken')})"""
light=len(sys.argv)>1
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,light,SEED+';'+IMG+SLOW+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#games',2500)
    pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})");pg.wait_for_timeout(500)
    for n in ('Hottest','Most wanted','Rising','Best deals'):
        ok=pg.evaluate("n=>{const b=[...document.querySelectorAll('body>#app .mpvt [data-mpv]')].find(b=>b.textContent===n&&!b.classList.contains('cp'));if(b)b.click();return !!b}",n);pg.wait_for_timeout(250)
    pg.wait_for_timeout(500)
    sc=pg.evaluate("()=>{const p=document.querySelector('body>#app .mppanel.mp-st');let e=p;while(e&&!(e.scrollHeight>e.clientHeight+2&&/auto|scroll/.test(getComputedStyle(e).overflowY)))e=e.parentElement;if(e){e.scrollTop+=520;return e.className}return 'page'}")
    if sc=='page':pg.evaluate("scrollBy(0,520)")
    for t in (300,1200,2500):
        pg.wait_for_timeout(t if t==300 else t-300 if t==1200 else 1300);print(t,'scroller',sc[:30],'imgs set',pg.evaluate("window.__imgN||0"));print('  ',pg.evaluate(ST))
    pg.screenshot(path='/tmp/ks/thslow.png');print([e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close();b.close()
