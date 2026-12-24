exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
X='''html body #app .pfw.mockl .pfb .pfacts>.pfadd:is(#zz#zz#zz#zz#zz#zz#zz#zz#zz,button){background:transparent!important;border:1px solid rgba(255,255,255,.3)!important;color:#67E8F9!important;height:44px;box-shadow:none!important}
html body #app .pfw.mockl .pfb .pfacts>.pfob.rd:is(#zz#zz#zz#zz#zz#zz#zz#zz#zz,button){color:#FB7185!important}
html body #app .pfw.mockl .pfb .pfmenu>.rd:is(#zz#zz#zz#zz#zz#zz#zz#zz#zz,button){color:#FB7185!important}
html body #app .pfw.mockl .pflist>.pfr .pft2:is(#zz#zz#zz#zz#zz#zz,a){flex:1 1 auto!important;max-width:none!important}'''
CSS='html body #app .pfw.mockl .pfb .pftr>.pfmore>summary:is(#zz#zz#zz#zz#zz#zz#zz#zz,summary){width:36px;height:36px}\nhtml body #app .pfw.mockl .pfb .pftr>.pfmore>.pfmenu:is(#zz#zz#zz#zz#zz#zz#zz#zz,div){left:auto!important;right:0!important;top:calc(100% + 8px)!important;bottom:auto!important}\nhtml body #app .pfw.mockl .pfb .pfacts>.pfico:is(#zz#zz#zz#zz#zz#zz#zz#zz,div){display:none!important}\nhtml body #app .pfw.mockl .pfb .pfacts>.pfob:is(#zz#zz#zz#zz#zz#zz#zz#zz,button){flex:1 1 0!important;min-width:0!important;max-width:none!important;flex-direction:row!important;gap:7px;height:44px;padding:0 10px!important;border-radius:22px;background:transparent!important;border:1px solid light-dark(rgb(0 0 0/.22),rgba(255,255,255,.26))!important;color:var(--bone)!important;font:600 14px Inter,sans-serif!important;white-space:nowrap}\nhtml body #app .pfw.mockl .pfb .pfacts>.pfob>span:is(#zz#zz#zz#zz#zz#zz#zz#zz,span){width:auto;height:auto;background:none!important;color:inherit!important;display:inline-flex}\nhtml body #app .pfw.mockl .pfb .pfacts:not(.pfnone)>.pfadd:is(#zz#zz#zz#zz#zz#zz#zz#zz,button){flex:1 1 0!important;justify-content:center;margin-left:0!important}'
JS=r"""(v)=>{document.querySelector('.pfw').classList.add('mockl');const card=document.querySelector('.pfb');const tr=card.querySelector('.pftr'),ac=card.querySelector('.pfacts');
const more=ac.querySelector('.pfmore');if(more){tr.insertBefore(more,tr.querySelector('.pfgear'))}
ac.querySelector('.pfico')&&(ac.querySelector('.pfico').style.display='none');
const ed=ac.querySelector('.pfedit'),pu=ac.querySelector('.pull');
ed.className='pfa pfob';ed.innerHTML='<span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20h4L19 9l-4-4L4 16z"/></svg></span>Edit lot';
if(v=='B'){const m=tr.querySelector('.pfmenu');pu.className='pfa rd';pu.setAttribute('role','menuitem');pu.style.color='light-dark(#C2364D,#FB7185)';pu.innerHTML='<span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></span>Cancel this basket';m.appendChild(pu);tr.querySelector('.pfmore').open=true}
else{pu.className='pfa pfob rd';pu.style.color='light-dark(#C2364D,#FB7185)';pu.innerHTML='<span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></span>Cancel lot'}
document.querySelectorAll('.pflist>.pfr .pfrv').forEach(e=>{e.style.marginLeft='auto'});}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for v in 'AB':
        ctx,pg,errs=page(b,False,False,SEED+';'+IMG+W);pg.set_viewport_size({'width':1300,'height':760});pg.goto(BASE+'#basket-lt');pg.wait_for_timeout(2500)
        pg.add_style_tag(content=CSS+X);pg.evaluate(JS,v);pg.wait_for_timeout(300);pg.screenshot(path=f'tools/mock/dec23/lotact/desk{v}.png',clip={'x':70,'y':85,'width':740,'height':560})
        ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#basket-lt');pg.wait_for_timeout(2500)
        pg.add_style_tag(content=CSS+X);pg.evaluate(JS,v);pg.wait_for_timeout(300);pg.screenshot(path=f'tools/mock/dec23/lotact/phone{v}.png')
