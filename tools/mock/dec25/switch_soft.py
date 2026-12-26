# Dec 25 19:56: This market / Reviews with the border toned down to the cards' line grey, and a clearer light mode shift. The app is not changed
import base64
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
Z=':is('+'#zz'*110+',button,div,a)';S='html body #app :is(button.msm,button.msr)'
L='inset 0 0 0 1px var(--n-line)'
def sw(fill,ring=L,track='',more=''):
    return f"{S}.on{Z}{{background:{fill}!important;box-shadow:{ring}!important}}"+(f"html body #app .mkm{Z}{{{track}}}" if track else '')+more
OFF=f"{S}:not(.on){Z}{{color:var(--n-t3)!important}}{S}:not(.on){Z} *{{color:var(--n-t3)!important}}"
BOLD=f"{S}.on{Z}{{font-weight:600!important}}{S}.on{Z} b{{font-weight:600!important}}"
N=[('Now','Dark grey border',''),
('1. Softer border only','Same fill, border in the card line grey',sw('var(--n-s3)')),
('2. Softer border, white track','The grey only sits behind the picked side',sw('var(--n-s3)',track='background:var(--n-s1)!important;box-shadow:inset 0 0 0 1px var(--n-line)!important')),
('3. White on grey','Picked side turns white on a darker grey track',sw('var(--n-s1)',track='background:var(--n-s3)!important')),
('4. Deeper grey','Picked side one shade darker than any now',sw('light-dark(color-mix(in srgb,var(--n-t3) 30%,var(--n-s1)),var(--n-s3))')),
('5. Softer border, stronger words','Fill as now, picked words bolder, the other side lighter',sw('var(--n-s3)',more=OFF+BOLD))]
if __name__=='__main__':
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx,pg,errs=page(br,True,True,'');W=pg.wait_for_timeout;pg.goto(BASE+'#g-n64-420');W(4500)
        par=pg.evaluate("(e=>{const p=e.parentElement;const c=getComputedStyle(p);p.classList.add('mkm');return [p.className,c.backgroundColor,c.boxShadow]})([...document.querySelectorAll('#app button.msm')].find(e=>e.offsetParent))");print('CT',par)
        for s in('msm','msr'):
            pg.evaluate("k=>[...document.querySelectorAll('#app button.'+k)].find(e=>e.offsetParent).click()",s);W(1500)
            y=pg.evaluate("(e=>{e.parentElement.classList.add('mkm');return e.parentElement.getBoundingClientRect().y})([...document.querySelectorAll('#app button.msm')].find(e=>e.offsetParent))")
            for m in('light','dark'):
                pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",m)
                for i,n in enumerate(N):
                    pg.evaluate("c=>{let s=document.getElementById('mk');if(!s){s=document.createElement('style');s.id='mk'}s.textContent=c;document.body.appendChild(s)}",n[2]);W(300);pg.screenshot(path=f'/tmp/ss_{s}_{m}_{i}.png',clip={'x':18,'y':y-14,'width':354,'height':122})
        b6=lambda f:base64.b64encode(open(f,'rb').read()).decode();p=br.new_page(viewport={'width':780,'height':1000},device_scale_factor=2)
        for m,bg,t,t2 in(('light','#F4F6F9','#0E1524','#4E576B'),('dark','#0E1524','#E7E9EE','#9199AC')):
            p.set_content(f"<body style='margin:0;padding:18px 24px;background:{bg};color:{t};font-family:Inter,Arial'>"+''.join(f"<div style='margin-bottom:14px'><span style='font-size:17px;font-weight:600'>{n[0]}</span><span style='font-size:13px;color:{t2};margin-left:9px'>{n[1]}</span><div style='display:flex;gap:16px;margin-top:7px'>"+''.join(f"<img style='width:354px;border-radius:10px' src='data:image/png;base64,{b6(f'/tmp/ss_{s}_{m}_{i}.png')}'>" for s in('msm','msr'))+"</div></div>" for i,n in enumerate(N))+"</body>");p.wait_for_timeout(500);p.screenshot(path=f'/tmp/Picked side softer {m}.png',full_page=True)
