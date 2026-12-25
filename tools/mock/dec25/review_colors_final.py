# Dec 25: colours for the reviews side of an item page (JD: the green and red need to change). Real page, colours swapped on top; the app is not changed
import base64
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
P={'t1':('#0E1524','#E7E9EE'),'t2':('#4E576B','#9199AC'),'want':('#8A5A00','#F5B82E'),'sell':('#0D6E89','#67E8F9'),'up':('#00873C','#4ADE80'),'dn':('#C2364D','#FB7185')}
mx=lambda a,b,p:'#'+''.join('%02X'%round(int(a[i:i+2],16)*p+int(b[i:i+2],16)*(1-p)) for i in(1,3,5))
P['up2']=(mx('#00873C','#0E1524',.55),mx('#4ADE80','#9199AC',.45));P['dn2']=(mx('#C2364D','#0E1524',.6),mx('#FB7185','#9199AC',.5))
# (JD, 11:26 "that green with rust and show the light mode") the final pair, both modes
N=[('Light mode','Deep green and deep red',P['up2'][0],P['dn2'][0],None),('Dark mode','Same green, with the red you picked',P['up2'][1],'#CE835F',(P['up2'][1],'#83452E'))]
Z=':is('+'#zz'*95+',div)'
if __name__=='__main__':
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for i,(a,b,gg,rr,btn) in enumerate(N):
            mode=''
            ctx,pg,errs=page(br,True,True,'');W=pg.wait_for_timeout;pg.goto(BASE+'#g-n64-420');W(4000);pg.set_viewport_size({'width':390,'height':1120});W(600);pg.evaluate("[...document.querySelectorAll('#app button,#app a')].find(e=>/^Reviews/.test(e.textContent.trim())&&e.offsetParent).click()");W(1800)
            for k,m in ((i,('light','dark')[i]),):
                pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m;scrollTo(0,0)}",m);W(300)
                G,R=gg,rr;base=[P['up'][k],P['dn'][k]]
                pg.evaluate("""a=>{const [G,R,U,D,mode,t1,t2,dark]=a,rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),is=(c,h)=>{const m=(c.match(/[\\d.]+/g)||[]).map(Number),x=rgb(h);return m.length>=3&&Math.abs(m[0]-x[0])+Math.abs(m[1]-x[1])+Math.abs(m[2]-x[2])<4};
                 document.querySelectorAll('[data-mk]').forEach(e=>{e.style.cssText=e.dataset.mk;delete e.dataset.mk});const L=[];
                 document.querySelectorAll('.rvn>i').forEach(z=>z.parentNode.textContent=z.parentNode.textContent);for(const e of document.querySelectorAll('body *')){if(e.closest('header,.lbl')||!e.getClientRects().length)continue;const c=getComputedStyle(e);for(const [p,q] of [['color','color'],['background-color','backgroundColor']]){const s=is(c[q],U)?0:is(c[q],D)?1:-1;if(s>=0)L.push([e,p,s])}}
                 for(const [e,p,s] of L){if(e.dataset.mk==null)e.dataset.mk=e.style.cssText;let v=s?R:G;
                  if(mode){const btn=p=='background-color';if(btn){if(e.matches('.gpb')){e.style.setProperty('background','transparent','important');e.style.setProperty('box-shadow','inset 0 0 0 1px var(--n-line)','important');e.style.setProperty('color',t1,'important');continue}v=t1}
                   else{const arrow=e.matches('.rvn');v=s?t2:t1;if(arrow&&mode=='dots'){const n=e.textContent.replace('▲','').trim();e.innerHTML='<i style="font-style:normal;color:'+(s?R:G)+'!important">▲</i> '+n;}if(arrow)v=t1}}
                  e.style.setProperty(p,v,'important')}}""",[G,R,base[0],base[1],mode,P['t1'][k],P['t2'][k],k])
                btn and pg.evaluate("a=>document.querySelectorAll('#app .gpb.a,#app .gpb.b').forEach(e=>{e.style.setProperty('background',a[e.classList.contains('a')?0:1],'important');if(e.classList.contains('b'))e.style.setProperty('color','#E7E9EE','important')})",btn);pc=(10,14)[k];n=P['t2'][k];bg=(n,n) if mode=='dots' else (G,R);S='html body #app .dpb .hmr'
                css=''.join(f"{S} .hmc.{c}{Z}::before{{background:color-mix(in srgb,{x} {pc}%,transparent)!important}}{S}.top .hmc.{c}{Z}{{box-shadow:inset 0 0 0 1px color-mix(in srgb,{x} 40%,transparent)!important}}" for c,x in zip('ab',bg))
                pg.evaluate("c=>{let s=document.getElementById('mk');if(!s){s=document.createElement('style');s.id='mk'}s.textContent=c;document.body.appendChild(s)}",css);W(350);pg.screenshot(path=f'/tmp/rc{i}{m}.png',clip={'x':0,'y':56,'width':390,'height':1064})
            ctx.close()
        b6=lambda f:base64.b64encode(open(f,'rb').read()).decode();p=br.new_page(viewport={'width':860,'height':1180},device_scale_factor=2)
        p.set_content("<body style='margin:0;font-family:Inter,Arial;display:flex'>"+''.join(f"<div style='width:390px;height:1180px;padding:0 20px;background:{bg};color:{t}'><div style='font-size:20px;font-weight:600;padding-top:18px'>{n[0]}</div><div style='font-size:14px;color:{t2};margin:2px 0 10px'>{n[1]}</div><img src='data:image/png;base64,{b6(f'/tmp/rc{i}'+('light','dark')[i]+'.png')}' style='width:390px;border-radius:14px'></div>" for i,(n,(bg,t,t2)) in enumerate(zip(N,(('#E3E8EF','#0E1524','#4E576B'),('#0E1524','#E7E9EE','#9199AC')))))+"</body>");p.wait_for_timeout(500);p.screenshot(path='/tmp/Review colors light and dark.png')
def lum(h):
    f=lambda v:(v/12.92 if v<=.03928 else ((v+.055)/1.055)**2.4);r=[f(int(h[i:i+2],16)/255) for i in(1,3,5)];return .2126*r[0]+.7152*r[1]+.0722*r[2]
ct=lambda a,b:round((max(lum(a),lum(b))+.05)/(min(lum(a),lum(b))+.05),1)
for n,bg in zip(N,('#FFFFFF','#151D2E')):print('CT',n[0],n[2:4],[ct(c,mx(c,bg,.14)) for c in n[2:4]])
