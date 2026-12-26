# Dec 25: ways to show what is picked in the Market / Explore strip (JD 19:18). The app is not changed
import base64
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
Z=':is('+'#zz'*100+',a)';A='html body #app a.brbrowse.on'+Z;B='html body #app .brquick a.on'+Z
al=lambda d:f"{A},{B}{{{d}}}"
inner=lambda col:f"{A} *,{B} *{{color:{col}!important}}"
N=[('Now','You can\'t tell what is picked',''),
('1. Same as This market','Grey fill with a thin border',al('background:var(--n-s3)!important;box-shadow:inset 0 0 0 1px var(--n-t2)!important')),
('2. Dark border','Only the outline changes',al('box-shadow:inset 0 0 0 2px var(--n-t1)!important')),
('3. Filled','Same as All / Games / Hardware',al('background:var(--n-t1)!important;color:var(--n-on)!important')+f":is({A},{B}) :not(#q#q#q#q){{color:var(--n-on)!important}}{A} *{{color:var(--n-on)!important}}{B} *{{color:var(--n-on)!important}}"),
('4. Gold border','Matches the Markets icon in the bottom bar',al('box-shadow:inset 0 0 0 2px var(--x-want)!important')),
('5. Bar underneath','A short line, like a tab',f"{A},{B}{{background-image:linear-gradient(var(--n-t1),var(--n-t1))!important;background-size:28px 3px!important;background-repeat:no-repeat!important;background-position:center bottom 5px!important}}")]
if __name__=='__main__':
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx,pg,errs=page(br,True,True,'');W=pg.wait_for_timeout;pg.goto(BASE+'#g-n64-420');W(4500);pg.evaluate("[...document.querySelectorAll('#app a')].find(e=>/^Retro games/.test(e.textContent.trim())).click()");W(3500)
        for s in('market','maker'):
            if s=='maker':pg.evaluate("[...document.querySelectorAll('#app .brquick a')].find(e=>e.offsetParent&&/^By maker/.test(e.textContent.trim())).click()");W(2500)
            y=pg.evaluate("document.querySelector('#app a.brbrowse').getBoundingClientRect().y")
            for m in('light','dark'):
                pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",m)
                for i,n in enumerate(N):
                    pg.evaluate("c=>{let s=document.getElementById('mk');if(!s){s=document.createElement('style');s.id='mk'}s.textContent=c;document.body.appendChild(s)}",n[2]);W(300);pg.screenshot(path=f'/tmp/xs_{s}_{m}_{i}.png',clip={'x':4,'y':y-10,'width':382,'height':141})
        b6=lambda f:base64.b64encode(open(f,'rb').read()).decode();p=br.new_page(viewport={'width':828,'height':1130},device_scale_factor=2)
        for m,bg,t,t2 in(('light','#F4F6F9','#0E1524','#4E576B'),('dark','#0E1524','#E7E9EE','#9199AC')):
            p.set_content(f"<body style='margin:0;padding:20px 24px;background:{bg};color:{t};font-family:Inter,Arial'><div style='display:flex;gap:16px;font-size:13px;color:{t2}'><div style='width:382px'>On the Market page</div><div>On the By maker page</div></div>"+''.join(f"<div style='margin-top:14px'><span style='font-size:18px;font-weight:600'>{n[0]}</span><span style='font-size:14px;color:{t2};margin-left:10px'>{n[1]}</span><div style='display:flex;gap:16px;margin-top:4px'>"+''.join(f"<img style='width:382px' src='data:image/png;base64,{b6(f'/tmp/xs_{s}_{m}_{i}.png')}'>" for s in('market','maker'))+"</div></div>" for i,n in enumerate(N))+"</body>");p.wait_for_timeout(500);p.screenshot(path=f'/tmp/Explore selected {m}.png',full_page=True)
