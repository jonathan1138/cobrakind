# Markets page mock (JD, Dec 22): slide ruler for the market groups, no section header, Create market in each group header,
# no Aggregator button, the list in a card that pulls up over the hero and the ruler
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
CSS='''
#app .mkr{position:relative;margin:8px -6px 4px;height:52px;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 22%,#000 78%,transparent 100%);mask-image:linear-gradient(90deg,transparent 0,#000 22%,#000 78%,transparent 100%)}
#app .mkr>.tr{position:absolute;top:0;left:0;display:flex;height:52px;align-items:center;white-space:nowrap}
#app .mkr>.tr>b{flex:none;padding:0 14px;font:500 14px Inter,sans-serif;color:var(--smoke)}
#app .mkr>.tr>b small{font:500 11px Inter,sans-serif;margin-left:5px;opacity:.7}
#app .mkr>.tr>b.cen{color:#F5B82E;font-weight:600}
#app .mkr>i{position:absolute;top:50%;height:36px;transform:translateY(-50%);border-radius:999px;background:rgba(245,184,46,.12);box-shadow:inset 0 0 0 1px rgba(245,184,46,.5)}
html[data-theme=light] #app .mkr>.tr>b.cen{color:#276cc3}
html[data-theme=light] #app .mkr>i{background:rgba(39,108,195,.12);box-shadow:inset 0 0 0 1px rgba(39,108,195,.5)}
#app .mksh{position:relative;margin:6px 8px 0;border-radius:24px 24px 0 0;background:#131c30;box-shadow:inset 0 0 0 1px rgba(255,255,255,.10);padding:24px 6px 0}
#app .mksh::before{content:"";position:absolute;top:9px;left:50%;width:36px;height:4px;margin-left:-18px;border-radius:2px;background:rgba(255,255,255,.28)}
html[data-theme=light] #app .mksh{background:rgb(10,10,12)}
#app .mksh>.w{padding-left:0!important;padding-right:0!important}
#app .mksh.pin{position:fixed;left:0;right:0;margin:0;top:var(--hb);bottom:var(--tb);overflow:hidden;border-radius:22px 22px 0 0;z-index:40}
html body #app>.hubhd:is(#zz#zz#zz#zz,div),html body #app>.hubhd *{z-index:0!important}
#app .mksh.pin>.scr{position:absolute;inset:24px 6px 0;overflow:hidden}
#app .mksh.pin.keep>.mkr{position:relative;z-index:2;margin:0 -6px 0;background:#131c30}
html[data-theme=light] #app .mksh.pin.keep>.mkr{background:rgb(10,10,12)}
#app .mksh.pin.keep>.scr{inset:76px 6px 0}
#app .gname.mkg{display:flex!important;align-items:center;gap:10px}
#app .gname.mkg>span{display:flex;flex-direction:column;gap:2px;min-width:0;flex:1}
#app .gname.mkg>span>small{margin:0!important}
#app .gname.mkg>a{flex:none;display:inline-flex;align-items:center;gap:5px;font:500 12.5px Inter,sans-serif;color:var(--mist)!important;text-decoration:none;padding:6px 2px;background:none!important;border:0!important}
#app .gname.mkg>a svg{width:13px;height:13px}
@media(min-width:761px){#app .mksh{margin:10px auto 0;max-width:1180px;border-radius:24px;padding:24px 16px 20px}#app .mksh::before{display:none}#app .mkr{max-width:760px;margin:10px auto 4px}}
'''
JS='''([pin,keep])=>{const s=document.createElement('style');s.textContent=window.__CSS;document.head.appendChild(s);const app=document.querySelector('#app');
 const tabs=app.querySelector('.shw')||app.querySelector('nav.ptabs').parentElement;const A=[...tabs.querySelectorAll('nav a')].map(a=>[a.firstChild.textContent,a.querySelector('small').textContent,a.classList.contains('on')]);
 tabs.closest('.w').style.display='none';const hb=app.querySelector('.hubbtns');if(hb)hb.style.display='none';
 app.querySelectorAll('.cats-sec>.sechd').forEach(h=>h.style.display='none');
 const P='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>';
 app.querySelectorAll('.gname').forEach(h=>{const sm=h.querySelector('small');const t=h.firstChild.textContent;h.classList.add('mkg');h.innerHTML='<span><b>'+t+'</b>'+(sm?sm.outerHTML:'')+'</span><a href="#new-market">'+P+'Create market</a>'});
 const ci=A.findIndex(a=>a[2]),n=A.length,L=[...A,...A,...A];
 const r=document.createElement('div');r.className='mkr';r.innerHTML='<div class="tr">'+L.map((a,i)=>'<b class="'+(i===n+ci?'cen':'')+'">'+a[0]+'<small>'+a[1]+'</small></b>').join('')+'</div><i></i>';
 const hero=app.querySelector('.hubhd');const list=[...app.children].slice(-1)[0];
 const sh=document.createElement('div');sh.className='mksh';hero.after(r);r.after(sh);sh.appendChild(list);
 const place=()=>{const tr=r.querySelector('.tr'),c=tr.children[n+ci],W=r.clientWidth;tr.style.transform='translateX('+Math.round(W/2-(c.offsetLeft+c.offsetWidth/2))+'px)';const lz=r.querySelector('i');lz.style.width=(c.offsetWidth+4)+'px';lz.style.left=Math.round(W/2-(c.offsetWidth+4)/2)+'px'};place();
 const hd=document.querySelector('body>header').getBoundingClientRect().bottom,tb=document.querySelector('.tabbar');document.documentElement.style.setProperty('--hb',hd+'px');document.documentElement.style.setProperty('--tb',(tb&&tb.offsetHeight&&innerWidth<=760?innerHeight-tb.getBoundingClientRect().top:0)+'px');
 if(pin){hero.style.visibility='hidden';if(!keep)r.style.visibility='hidden';sh.classList.add('pin');if(keep){sh.classList.add('keep');sh.prepend(r)}const sc=document.createElement('div');sc.className='scr';sc.appendChild(list);sh.appendChild(sc);list.style.transform='translateY(-'+pin+'px)';place()}}'''
V=[(True,False,'A  resting',None,0),(True,False,'A  pulled up over hero + ruler',(1,0),0),(True,False,'B  pulled up, ruler rides on top',(1,1),0),
   (True,True,'light  resting',None,0),(True,True,'light  pulled up (A)',(1,0),0),(False,False,'desktop',None,0),(False,True,'desktop light',None,0)]
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for k,(ph,light,name,pin,_) in enumerate(V):
        ctx,pg,errs=page(b,ph,light,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(2200)
        print(k,pg.evaluate("!!document.querySelector('#app .shw')"),flush=True);pg.evaluate("c=>{window.__CSS=c}",CSS);pg.evaluate(JS,[pin[0]*260 if pin else 0,bool(pin and pin[1])]);pg.wait_for_timeout(500)
        p=f'/tmp/ks/h23_{k}.png';pg.screenshot(path=p);shots.append((name,p,ph));ctx.close()
    b.close()
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
ph=[x for x in shots if x[2]];dk=[x for x in shots if not x[2]]
w,h=Image.open(ph[0][1]).size;W1,H1=w//2,h//2
S=Image.new('RGB',(5*(W1+20)+20,H1+50),(255,255,255));d=ImageDraw.Draw(S)
for i,(n,p,_) in enumerate(ph):x=20+i*(W1+20);d.text((x,12),f'{i+1}  {n}',fill='black',font=F);S.paste(Image.open(p).resize((W1,H1)),(x,40))
S.save('tools/mock/hub23/mock.png')
dw=Image.open(dk[0][1]).size;D=Image.new('RGB',(dw[0]//2*2+60,dw[1]//2+50),(255,255,255));d=ImageDraw.Draw(D)
for i,(n,p,_) in enumerate(dk):x=20+i*(dw[0]//2+20);d.text((x,12),f'{6+i}  {n}',fill='black',font=F);D.paste(Image.open(p).resize((dw[0]//2,dw[1]//2)),(x,40))
D.save('tools/mock/hub23/mock2.png');print(S.size,D.size)
