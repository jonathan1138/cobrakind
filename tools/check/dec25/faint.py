# Dec 25 23:37: no filled button or chip with words that fade into its own colour (contrast under 3), light and dark; sell buttons are the sell blue
import json
src=open('/home/claude/cobrakind/tools/check/dec25/fields.py').read();exec(src[:src.index('F=0')]);exec(src[src.index('colls=[{'):].split('\n')[0]);F=0
A="""()=>{const P=c=>{const m=c.match(/[\\d.]+/g).map(Number);return m.length>3?m:[...m,1]},L=([r,g,b])=>{const f=v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4};return .2126*f(r)+.7152*f(g)+.0722*f(b)};
return [...document.querySelectorAll('button,a,.lst,.bxchip,[class*=tag]')].filter(e=>e.offsetWidth&&!e.closest('[inert]')&&!e.disabled&&e.textContent.trim()&&e.textContent.length<50).map(e=>{const c=getComputedStyle(e);if(!/^rgb/.test(c.backgroundColor)||!/^rgb/.test(c.color))return 0;const b=P(c.backgroundColor),t=P(c.color);if(b[3]<.95||t[3]<.95||+c.opacity<1)return 0;
if([...e.childNodes].every(n=>n.nodeType!==3||!n.data.trim()))return 0;const x=L(b),y=L(t),k=(Math.max(x,y)+.05)/(Math.min(x,y)+.05);return k<3?[e.textContent.trim().slice(0,40),e.className,c.backgroundColor,c.color,+k.toFixed(2)]:0}).filter(Boolean)}"""
C=json.loads(json.dumps(colls))
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,ph,"localStorage.setItem('ck-agg','[\"m:items\"]');localStorage.setItem('ck-colls',%s)"%json.dumps(json.dumps(C)));pg.goto(BASE+'#home');pg.wait_for_timeout(4000)
        for h in('#home','#markets','#m-aggregator','#games','#g-n64-420','#post-16vl4ci','#baskets','#basket-at','#basket-b1','#basket-mystuff','#watchlist','#me-posts','#messages'):
            go(pg,h,3000)
            for m in('light','dark'):
                pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",m);pg.wait_for_timeout(250)
                b=pg.evaluate(A)
                if b:F+=1;print('FAIL',ph,h,m,b[:4])
                if h=='#basket-at':
                    v=pg.evaluate("(()=>{const p=document.createElement('i');p.style.color='var(--x-sell)';document.body.append(p);const c=getComputedStyle(p).color;p.remove();return getComputedStyle(document.querySelector('[data-bkgo]')).backgroundColor===c})()")
                    if not v:F+=1;print('FAIL sell these',ph,m)
                    if ph:pg.screenshot(path=f'/tmp/se_{m}.png')
        ctx.close()
print('FAILS',F)
