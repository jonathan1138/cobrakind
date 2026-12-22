exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg)
    T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
    pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#baskets',3000)
    # find the scroller and scroll to the explore rows
    info=pg.evaluate("""()=>{const c=[...document.querySelectorAll('#app .bkex .bkexc')].find(x=>/Spider|Funko/.test(x.textContent))||document.querySelector('#app .bkex .bkexc');c.scrollIntoView({block:'center'});let p=c,sc=null;while(p){const s=getComputedStyle(p);if(/(auto|scroll)/.test(s.overflowY)&&p.scrollHeight>p.clientHeight){sc=p;break}p=p.parentElement}return {sc:sc?sc.className:'window',top:sc?sc.scrollTop:scrollY}}""")
    pg.wait_for_timeout(1000);print('real', pg.evaluate("(()=>{const sc=document.querySelector('body>#app .pfscroll');return [sc.scrollTop,sc.scrollHeight,sc.clientHeight,Math.round(sc.getBoundingClientRect().top),[...document.querySelectorAll('body>#app .bkex .bkexm')].map(e=>Math.round(e.getBoundingClientRect().top)).join(',')]})()"));print('before',info,pg.evaluate("scrollY"),pg.evaluate("[...document.querySelectorAll('body>#app .bkex .bkexm')].map(e=>Math.round(e.getBoundingClientRect().height)).join(',')"))
    pg.screenshot(path='/tmp/ks/bb0.jpg',type='jpeg',quality=50)
    box=pg.evaluate("(()=>{const c=[...document.querySelectorAll('#app .bkex .bkexc')].find(x=>{const r=x.getBoundingClientRect();return r.top>100&&r.bottom<innerHeight-60});const r=c.getBoundingClientRect();return [r.left+r.width/2,r.top+40,c.textContent.slice(0,30)]})()")
    print('tap',box);pg.touchscreen.tap(box[0],box[1]);pg.wait_for_timeout(2500);print('now at',pg.evaluate('location.hash'))
    T('touchStart',[{'x':6,'y':420}])
    for i in range(1,8):T('touchMove',[{'x':6+i*20,'y':420}]);pg.wait_for_timeout(16)
    pg.wait_for_timeout(150);pg.screenshot(path='/tmp/ks/bb1.jpg',type='jpeg',quality=50)
    print('copy',pg.evaluate("(()=>{const u=document.querySelector('.ckunder');if(!u)return 'no ckunder '+[...document.querySelectorAll('body>div[id^=ck]')].map(d=>d.id+'.'+d.className).join(' ');const sc=u.querySelector('.pfscroll');const f=[...u.querySelectorAll('.bkex .bkexm')].map(e=>Math.round(e.offsetHeight));const fp=[...u.querySelectorAll('.bkex .bkexm')].map(e=>Math.round(e.getBoundingClientRect().top));return [sc&&sc.scrollTop,sc&&sc.scrollHeight,sc&&sc.clientHeight,sc&&Math.round(sc.getBoundingClientRect().top),f.join(','),fp.join(',')]})()"))
    for i in range(8,16):T('touchMove',[{'x':6+i*20,'y':420}]);pg.wait_for_timeout(16)
    T('touchEnd',[])
    for k in range(14):
        pg.screenshot(path=f'/tmp/ks/bb2_{k:02d}.jpg',type='jpeg',quality=40)
        print(k,pg.evaluate("(()=>{const sc=document.querySelector('body>#app .pfscroll');const f=[...document.querySelectorAll('body>#app .bkex .bkexm')].map(e=>Math.round(e.getBoundingClientRect().height));return [sc&&sc.scrollTop,scrollY,f.join(','),!!document.querySelector('.ckunder,.ckpushl'),document.querySelector('body>#app .bkex .bkexm')&&document.querySelector('body>#app .bkex .bkexm').style.containIntrinsicSize]})()"))
        pg.wait_for_timeout(30)
    pg.wait_for_timeout(800);pg.screenshot(path='/tmp/ks/bb3.jpg',type='jpeg',quality=50);print('end',pg.evaluate('location.hash'),pg.evaluate("scrollY"))
    ctx.close();b.close()
import glob
F=['/tmp/ks/bb0.jpg','/tmp/ks/bb1.jpg']+sorted(glob.glob('/tmp/ks/bb2_*.jpg'))+['/tmp/ks/bb3.jpg']
w,h=Image.open(F[0]).size;w2,h2=w//3,h//3;c=9;r=(len(F)+c-1)//c
S=Image.new('RGB',(c*(w2+4),r*(h2+4)),'white')
for i,f in enumerate(F):S.paste(Image.open(f).resize((w2,h2)),((i%c)*(w2+4),(i//c)*(h2+4)))
S.save('/tmp/ks/bb.jpg')
