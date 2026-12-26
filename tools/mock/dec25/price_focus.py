# Dec 25 22:07: ways to show the price field is ready for typing. The app is not changed
import base64
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
Z=':is('+'#zz'*110+',div,span,input,button,p,label)';P='html body .sheet '
def r(sel,css):return P+sel+Z+'{'+';'.join(x+'!important' for x in css.split(';') if x)+'}'
SNUG=r('.pprice','display:flex;align-items:center;justify-content:center;gap:2px')+r('.pprice>span','position:static;transform:none;top:0;margin:0;padding:0;flex:none;font-size:16px;line-height:36px;height:36px')+r('.pprice>input','flex:none;width:var(--w);min-width:0;padding:0;margin:0;text-align:left')
CUR=lambda h=22:r('.pprice','position:relative')+P+'.pprice'+Z+f"::after{{content:'';order:var(--o);flex:none;width:2px;height:{h}px;border-radius:1px;background:var(--x-want);margin:0 1px}}"
GOLD=r('.pprice>span','color:var(--x-want)')
FR=r('.pprice','border:0;border-radius:12px;background:var(--n-s1);box-shadow:inset 0 0 0 2px var(--x-want)')
N=[('Now','Only the thin line changes color',''),
('1. Gold box','A gold frame around the price, with a blinking cursor',SNUG+CUR()+GOLD+FR),
('2. Grey fill, gold line','The field fills in grey and its line gets thicker',SNUG+CUR()+GOLD+r('.pprice','border:0;border-radius:10px 10px 0 0;background:var(--n-s3);box-shadow:inset 0 -2px 0 var(--x-want)')),
('3. One gold row','The frame holds the minus, the price and the plus',SNUG+CUR()+GOLD+r('.pprice','border:0')+r('.pprow','position:relative')+P+'.pprow'+Z+"::before{content:'';position:absolute;left:0;top:0;width:270px;height:46px;border-radius:23px;box-shadow:inset 0 0 0 2px var(--x-want);pointer-events:none;z-index:2}"+r('.pprow>.pstep','box-shadow:none')),
('4. Spotlight','Gold box, and the rest of the form fades until you finish',SNUG+CUR()+GOLD+FR+P+".mkdim{opacity:.3!important}"),
('5. Big price','Larger number and cursor, thicker gold line, same height',SNUG+CUR(30)+GOLD+r('.pprice','border:0;box-shadow:inset 0 -2px 0 var(--x-want)')+r('.pprice>input','font-size:27px;height:36px')+r('.pprice>span','font-size:27px;line-height:36px'))]
if __name__=='__main__':
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx,pg,errs=page(br,True,True,'');W=pg.wait_for_timeout;pg.goto(BASE+'#g-n64-420');W(5000)
        pg.evaluate("()=>[...document.querySelectorAll('button,a')].find(e=>e.offsetWidth&&!e.closest('[inert]')&&e.textContent.includes('Post a want')).click()");W(1500)
        for v in('','55'):
            pg.locator('#pprice').fill(v);pg.locator('#pprice').focus();W(500)
            top=pg.evaluate("""()=>{const q=document.querySelector('#pprice'),row=q.closest('.pprow'),blk=row.closest('.pblk');for(const e of blk.parentElement.children)if(e!==blk)e.classList.add('mkdim');for(const e of blk.children)if(e!==row&&!e.matches('.plab'))e.classList.add('mkdim');row.querySelector('.pmq').classList.add('mkdim');return blk.getBoundingClientRect().y}""")
            for m in('light','dark'):
                pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",m)
                for i,n in enumerate(N):
                    big=i==5;w=(33 if big else 20) if v else (17 if big else 10)
                    css=n[2] and n[2]+P+f".pprice{Z}{{--w:{w}px;--o:{1 if v else 0}}}"+P+f".pprice>input{Z}{{order:{0 if v else 1}!important}}"+P+f".pprice>span{Z}{{order:-1!important}}"
                    pg.evaluate("c=>{document.getElementById('kbdone')?.remove();let s=document.getElementById('mk');if(!s){s=document.createElement('style');s.id='mk'}s.textContent=c;document.body.appendChild(s)}",css);W(300)
                    pg.screenshot(path=f'/tmp/pf_{v or 0}_{m}_{i}.png',clip={'x':2,'y':top-90,'width':386,'height':330} if not v else {'x':2,'y':top+28,'width':386,'height':62})
        b6=lambda f:base64.b64encode(open(f,'rb').read()).decode();p=br.new_page(viewport={'width':1290,'height':1000},device_scale_factor=2)
        for m,bg,t,t2 in(('light','#E3E8EF','#0E1524','#4E576B'),('dark','#0E1524','#E7E9EE','#9199AC')):
            im=lambda f,h:f"<img style='display:block;width:386px;border-radius:12px;margin-top:{h}px' src='data:image/png;base64,{b6(f)}'>"
            p.set_content(f"<body style='margin:0;padding:24px;background:{bg};color:{t};font-family:Inter,Arial'><div style='display:grid;grid-template-columns:repeat(3,386px);gap:28px 28px'>"+''.join(f"<div><div style='font-size:18px;font-weight:600'>{n[0]}</div><div style='font-size:13px;color:{t2};margin-top:3px'>{n[1]}</div>{im(f'/tmp/pf_0_{m}_{i}.png',10)}<div style='font-size:12px;color:{t2};margin-top:9px'>After typing 55</div>{im(f'/tmp/pf_55_{m}_{i}.png',5)}</div>" for i,n in enumerate(N))+"</div></body>");p.wait_for_timeout(500);p.screenshot(path=f'/tmp/Price field focus {m}.png',full_page=True)
