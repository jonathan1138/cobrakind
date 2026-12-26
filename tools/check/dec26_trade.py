# Dec 26 11:56: You get / You give: title band edge to edge in the side's color (gold, blue), readable (4.5:1), both modes, phone and desktop
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
Q="""()=>{const cv=document.createElement('canvas').getContext('2d',{willReadFrequently:true});const px=(...L)=>{cv.clearRect(0,0,1,1);L.forEach(c=>{cv.fillStyle=c;cv.fillRect(0,0,1,1)});return [...cv.getImageData(0,0,1,1).data]};
 const l=p=>{const f=v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4};return .2126*f(p[0])+.7152*f(p[1])+.0722*f(p[2])};
 const T=t=>{const i=document.createElement('i');i.style.color='var('+t+')';document.body.append(i);const c=getComputedStyle(i).color;i.remove();return c},sh=getComputedStyle(document.querySelector('.trsheet')).backgroundColor;
 return ['get','give'].map((k,n)=>{const e=document.querySelector('section.trside.'+k),h=e.querySelector('.trsh'),b=h.querySelector('b'),r=e.getBoundingClientRect(),q=h.getBoundingClientRect(),bg=px(sh,getComputedStyle(h).backgroundColor),c=getComputedStyle(b).color,L=[l(px(c)),l(bg)].sort((x,y)=>y-x);
  return {edge:[q.left-r.left,r.right-q.right,q.top-r.top].map(v=>+v.toFixed(1)),col:c===T(['--x-want','--x-sell'][n]),cr:+((L[0]+.05)/(L[1]+.05)).toFixed(2),tint:String(bg)!==String(px(sh))}})}"""
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,True,INIT);pg.goto(BASE+'#g-nes-1141');pg.wait_for_timeout(3500)
        pg.evaluate("[...document.querySelectorAll('.hmob .hmc.a')].find(e=>e.offsetWidth&&!e.closest('[inert]')&&!e.classList.contains('dpme')).click()");pg.wait_for_timeout(1800)
        pg.evaluate("[...document.querySelectorAll('button')].find(e=>e.offsetWidth&&!e.closest('[inert]')&&/^(Offer to sell|I have one|I have this|Sell )/.test(e.textContent.trim())).click()");pg.wait_for_timeout(1500)
        pg.evaluate("[...document.querySelectorAll('.kindsw button')].find(b=>/trade/i.test(b.textContent)).click()");pg.wait_for_timeout(2000)
        for m in('light','dark'):
            pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",m);pg.wait_for_timeout(300);r=pg.evaluate(Q);print(ph,m,r);pg.screenshot(path=f'/tmp/tg_{int(ph)}_{m}.png')
            if any(max(x['edge'])>1.1 or not x['col'] or not x['tint'] or x['cr']<4.5 for x in r):F+=1;print('FAIL')
        F+=len([e for e in errs if 'ERR_' not in e]);ctx.close()
print('FAILS',F)
