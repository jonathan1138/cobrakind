# Dec 25: colours for the reviews side of an item page (JD: the green and red need to change). Real page, colours swapped on top; the app is not changed
import base64
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
P={'t1':('#0E1524','#E7E9EE'),'t2':('#4E576B','#9199AC'),'want':('#8A5A00','#F5B82E'),'sell':('#0D6E89','#67E8F9'),'up':('#00873C','#4ADE80'),'dn':('#C2364D','#FB7185')}
mx=lambda a,b,p:'#'+''.join('%02X'%round(int(a[i:i+2],16)*p+int(b[i:i+2],16)*(1-p)) for i in(1,3,5))
P['up2']=(mx('#00873C','#0E1524',.55),mx('#4ADE80','#9199AC',.45));P['dn2']=(mx('#C2364D','#0E1524',.6),mx('#FB7185','#9199AC',.5))
# name, note, good, bad, mode: ''=everywhere, 'dots'=only the arrows, 'bars'=only the bars
N=[('Now','Green and red everywhere','up','dn',''),
('1. Gold and teal','Same pair as the market board','want','sell',''),
('2. Teal and gold','The pair turned round: teal is good','sell','want',''),
('3. Teal and grey','Only the good side has color','sell','t2',''),
('4. Gold and grey','Good side in our gold','want','t2',''),
('5. Green and grey','Keeps the green, drops the red','up','t2',''),
('6. Green and gold','Gold as a caution instead of red','up','want',''),
('7. No color','Near-black for good, grey for bad','t1','t2',''),
('8. Deep green and red','Same idea, much calmer shades','up2','dn2',''),
('9. Color only in the arrows','Words, buttons and bars go neutral','up','dn','dots'),
('10. Color only in the bars','Words and buttons go neutral','up','dn','bars'),
('11. Arrows only, teal and gold','Number 9 with our own pair','sell','want','dots')]
Z=':is('+'#zz'*95+',div)'
if __name__=='__main__':
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for i,(a,b,g,r,mode) in enumerate(N):
            ctx,pg,errs=page(br,True,True,'');W=pg.wait_for_timeout;pg.goto(BASE+'#g-n64-420');W(4000);pg.evaluate("[...document.querySelectorAll('#app button,#app a')].find(e=>/^Reviews/.test(e.textContent.trim())&&e.offsetParent).click()");W(1800)
            for k,m in enumerate(('light','dark')):
                pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m;scrollTo(0,0)}",m);W(300)
                G,R=P[g][k],P[r][k];base=[P['up'][k],P['dn'][k]]
                pg.evaluate("""a=>{const [G,R,U,D,mode,t1,t2,dark]=a,rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),is=(c,h)=>{const m=(c.match(/[\\d.]+/g)||[]).map(Number),x=rgb(h);return m.length>=3&&Math.abs(m[0]-x[0])+Math.abs(m[1]-x[1])+Math.abs(m[2]-x[2])<4};
                 document.querySelectorAll('[data-mk]').forEach(e=>{e.style.cssText=e.dataset.mk;delete e.dataset.mk});const L=[];
                 document.querySelectorAll('.rvn>i').forEach(z=>z.parentNode.textContent=z.parentNode.textContent);for(const e of document.querySelectorAll('body *')){if(e.closest('header,.lbl')||!e.getClientRects().length)continue;const c=getComputedStyle(e);for(const [p,q] of [['color','color'],['background-color','backgroundColor']]){const s=is(c[q],U)?0:is(c[q],D)?1:-1;if(s>=0)L.push([e,p,s])}}
                 for(const [e,p,s] of L){if(e.dataset.mk==null)e.dataset.mk=e.style.cssText;let v=s?R:G;
                  if(mode){const btn=p=='background-color';if(btn){if(e.matches('.gpb')){e.style.setProperty('background','transparent','important');e.style.setProperty('box-shadow','inset 0 0 0 1px var(--n-line)','important');e.style.setProperty('color',t1,'important');continue}v=t1}
                   else{const arrow=e.matches('.rvn');v=s?t2:t1;if(arrow&&mode=='dots'){const n=e.textContent.replace('▲','').trim();e.innerHTML='<i style="font-style:normal;color:'+(s?R:G)+'!important">▲</i> '+n;}if(arrow)v=t1}}
                  e.style.setProperty(p,v,'important')}}""",[G,R,base[0],base[1],mode,P['t1'][k],P['t2'][k],k])
                pc=(10,12)[k];n=P['t2'][k];bg=(n,n) if mode=='dots' else (G,R);S='html body #app .dpb .hmr'
                css=''.join(f"{S} .hmc.{c}{Z}::before{{background:color-mix(in srgb,{x} {pc}%,transparent)!important}}{S}.top .hmc.{c}{Z}{{box-shadow:inset 0 0 0 1px color-mix(in srgb,{x} 40%,transparent)!important}}" for c,x in zip('ab',bg))
                pg.evaluate("c=>{let s=document.getElementById('mk');if(!s){s=document.createElement('style');s.id='mk'}s.textContent=c;document.body.appendChild(s)}",css if i else '');W(350);pg.screenshot(path=f'/tmp/rc{i}{m}.png',clip={'x':14,'y':280,'width':362,'height':506})
            ctx.close()
        b6=lambda f:base64.b64encode(open(f,'rb').read()).decode();p=br.new_page(viewport={'width':1166,'height':1150},device_scale_factor=2)
        for j in range(4):
            I=range(j*3,j*3+3)
            p.set_content("<body style='margin:0;font-family:Inter,Arial'>"+f"<div style='background:#F4F6F9;color:#0E1524;padding:20px 24px 12px;display:flex;gap:16px'>"+''.join(f"<div style='width:362px'><div style='font-size:19px;font-weight:600'>{N[i][0]}</div><div style='font-size:14px;color:#4E576B;margin:2px 0 10px'>{N[i][1]}</div><img src='data:image/png;base64,{b6(f'/tmp/rc{i}light.png')}' style='width:362px;border-radius:12px;display:block'></div>" for i in I)+"</div><div style='background:#0E1524;padding:14px 24px 60px;display:flex;gap:16px'>"+''.join(f"<img src='data:image/png;base64,{b6(f'/tmp/rc{i}dark.png')}' style='width:362px;border-radius:12px'>" for i in I)+"</div></body>");p.wait_for_timeout(500);p.screenshot(path=f'/tmp/Review colors {j+1}.png')
