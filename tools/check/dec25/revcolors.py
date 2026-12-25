# Dec 25: reviews use their own four colours on every review screen, never the up / down green and red; prices keep theirs
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
import os
S="""()=>{const box=document.getElementById('intm'),root=box&&!box.hidden?box:document.getElementById('app'),U=[[0,135,60],[194,54,77],[74,222,128],[251,113,133]],V=[[6,84,49],[110,59,42],[113,184,152],[206,131,95],[131,69,46]],bad=[];let ok=0;for(const e of root.querySelectorAll('*')){if(!e.getClientRects().length||e.closest('.lbl,.clfk,.gart'))continue;for(const p of ['','::before','::after']){const c=getComputedStyle(e,p||null);if(p&&c.content=='none')continue;for(const k of ['color','backgroundColor','borderTopColor','borderLeftColor','boxShadow']){if(k=='color'&&(p||![...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim())))continue;if(/^border/.test(k)&&parseFloat(c[k.replace('Color','Width')])==0)continue;let v=(c[k].match(/rgba?\\(([\\d.]+), ([\\d.]+), ([\\d.]+)/)||[]).slice(1).map(Number);const z=c[k].match(/color\\(srgb ([\\d.]+) ([\\d.]+) ([\\d.]+)/);if(!v.length&&z)v=z.slice(1).map(x=>x*255);if(!v.length)continue;const h=A=>A.some(u=>u.every((x,j)=>Math.abs(x-v[j])<3));if(h(V))ok++;if(h(U))bad.push(e.tagName+'.'+String(e.className).slice(0,40)+p+' '+k+' '+e.textContent.trim().slice(0,20))}}}return [ok,[...new Set(bad)]]}"""
F=[]
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,ph,'');W=pg.wait_for_timeout;pg.goto(BASE+'#g-n64-420');W(4500);n=0
        ck=lambda t:pg.evaluate("t=>{const b=[...document.querySelectorAll('#app button,#app a')].find(e=>e.offsetParent&&new RegExp('^'+t).test(e.textContent.trim()));b&&b.click();return !!b}",t)
        def sn(l):
            for m in('light','dark'):
                pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",m);W(450);r=pg.evaluate(S);pg.screenshot(path=f"/tmp/rv_{int(ph)}_{l}_{m}.png")
                if r[1] or not r[0]:F.append((ph,l,m,r[0],r[1][:6]))
            pg.evaluate("document.getElementById('intm').hidden=true")
        ck('Reviews');W(1500);sn('item')
        o=pg.evaluate("[...document.querySelectorAll('#app .figs.rv>div')].filter(e=>e.offsetParent).some(e=>[...e.querySelectorAll('.d')].some(d=>d.scrollWidth>e.clientWidth+1))")
        if o:F.append((ph,'verdict too wide'))
        if pg.evaluate("[...document.querySelectorAll('.rvb .hmc')].some(e=>e.offsetParent&&getComputedStyle(e).opacity!='1')"):F.append((ph,'faded'))
        for k in 'ab':pg.evaluate("k=>[...document.querySelectorAll('.rvc.'+k)].find(e=>e.offsetParent).click()",k);W(900);sn('open_'+k)
        for k in 'ab':pg.evaluate("k=>[...document.querySelectorAll('button.gpb.'+k)].find(e=>e.offsetParent).click()",k);W(900);sn('write_'+k)
        pg.evaluate("document.querySelector('#app .gbk [data-act=x],#app')");up=pg.evaluate("(()=>{const e=document.createElement('i');e.style.color='var(--x-up)';document.body.append(e);const c=getComputedStyle(e).color;e.remove();return c})()")
        if up not in('rgb(74, 222, 128)','rgb(0, 135, 60)'):F.append(('prices',up))
        pg.evaluate("[...document.querySelectorAll('#app a')].find(e=>/^Retro games/.test(e.textContent.trim())).click()");W(3500);print('tab',ck('Reviews'));W(1500);sn('market')
        ck('Negative Reviews');W(900);sn('marketneg');F+=[e for e in errs if 'PAGEERR' in e];ctx.close()
print('FAILS',len(F));[print(x) for x in F]
