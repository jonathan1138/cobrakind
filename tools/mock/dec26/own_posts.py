exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
import time
n=int(time.time()*1000)
def mk(side,price,k):return {'id':n-k,'side':side,'title':'F-Zero','price':price,'cat':'retro-video-games','href':'#g-snes-431','item':'snes431','condName':'Complete in box','cond':1,'days':'30 days','ts':n}
OWN="localStorage.setItem('ck-posts',%s);"%json.dumps(json.dumps([mk("bid",190,1),mk('sell',420,2)]))
# Dec 26 09:31: ways to make your own posts stand out on the phone board. The app is not changed
import base64
Z='#zz'*150
def r(sel,css):
    o=''
    for k,v in(('a','want'),('b','sell')):o+=f"html body .hmob .hmc.{k}.dpme:is({Z},div){sel}{{"+';'.join(x+'!important' for x in css.replace('SIDE',f'var(--x-{v})').split(';') if x)+'}'
    return o
Y=' .dpnm>span:is('+Z+',span)';DOT=' .dpdt:is('+Z+',i)';AV=' .hmav:is('+Z+',i)'
PILL=r(DOT,'display:none')+r(Y,'background:SIDE;color:var(--n-on);border-radius:999px;padding:0 8px;font:600 10.5px/16px Inter,sans-serif;display:inline-block')
INI=r(AV,'background:SIDE;color:var(--n-on)')
BAR=lambda n:r('::before',f'background:color-mix(in srgb,SIDE {n}%,transparent)')
FRAME=r('','box-shadow:inset 0 0 0 1.5px SIDE;border-radius:10px')
BOLD=r(Y,'color:var(--n-t1);font-weight:600')
N=[('Now','Only the name says You',''),
('1. Filled You','A small filled tag in the side’s color',PILL),
('2. Colored initials','Your JD circle fills in, and You is darker',INI+BOLD),
('3. Stronger bar','Your bar is about three times as strong',BAR(32)+BOLD),
('4. Thin frame','A frame around your whole side of the row',FRAME+BOLD),
('5. Filled You and initials','Both ends marked, bar unchanged',PILL+INI),
('6. All of it, lighter','Filled You, filled initials and a slightly stronger bar',PILL+INI+BAR(22))]
if __name__=='__main__':
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);ctx,pg,errs=page(br,True,True,OWN);W=pg.wait_for_timeout;pg.goto(BASE+'#g-snes-431');W(5500)
        F="[...document.querySelectorAll('.hmbook .hmob .hmc.dpme')].filter(e=>e.offsetWidth&&!e.closest('[inert]'))"
        pg.evaluate(f"()=>{F}[0].scrollIntoView({{block:'center'}})");W(600)
        c=pg.evaluate(f"()=>{{const r={F}.map(e=>e.closest('.hmr').getBoundingClientRect());const t=Math.min(...r.map(x=>x.top)),b=Math.max(...r.map(x=>x.bottom));return [t,b]}}");print(c)
        clip={'x':16,'y':c[0]-66,'width':358,'height':min(c[1]-c[0]+132,400)}
        for m in('light','dark'):
            pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",m)
            for i,n in enumerate(N):
                pg.evaluate("c=>{let s=document.getElementById('mk');if(!s){s=document.createElement('style');s.id='mk'}s.textContent=c;document.body.appendChild(s)}",n[2]);W(350);pg.screenshot(path=f'/tmp/ow_{m}_{i}.png',clip=clip)
        b6=lambda f:base64.b64encode(open(f,'rb').read()).decode();p=br.new_page(viewport={'width':1560,'height':690},device_scale_factor=2)
        for m,bg,t,t2 in(('light','#E3E8EF','#0E1524','#4E576B'),('dark','#0E1524','#E7E9EE','#9199AC')):
            p.set_content(f"<body style='margin:0;padding:24px;background:{bg};color:{t};font-family:Inter,Arial'><div style='display:grid;grid-template-columns:repeat(4,358px);gap:26px'>"+''.join(f"<div><div style='font-size:18px;font-weight:600'>{n[0]}</div><div style='font-size:13px;color:{t2};margin:3px 0 10px'>{n[1]}</div><img style='width:358px;border-radius:12px;display:block' src='data:image/png;base64,{b6(f'/tmp/ow_{m}_{i}.png')}'></div>" for i,n in enumerate(N))+"</div></body>");p.wait_for_timeout(400);p.screenshot(path=f'/tmp/Your posts {m}.png',full_page=True)
