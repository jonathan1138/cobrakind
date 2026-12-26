# Dec 25: This market and Reviews show the same picked look, phone + desktop, both modes; phone review text is one step smaller and not cut
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=[]
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,ph,'');W=pg.wait_for_timeout;pg.goto(BASE+'#g-n64-420');W(4500)
        for m in('light','dark'):
            pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",m);L=[]
            for k in('msr','msm'):
                pg.evaluate("k=>[...document.querySelectorAll('#app button.'+k)].find(e=>e.offsetParent).click()",k);W(1500)
                L.append(pg.evaluate("k=>{const f=q=>{const e=[...document.querySelectorAll('#app button.'+q)].find(e=>e.offsetParent),c=getComputedStyle(e);return c.backgroundColor+' '+c.boxShadow+' '+c.color};return [f(k),f(k=='msr'?'msm':'msr')]}",k));pg.screenshot(path=f'/tmp/sw_{int(ph)}_{k}_{m}.png')
                if k=='msr' and ph and pg.evaluate("getComputedStyle([...document.querySelectorAll('.rvb .rvn')].find(e=>e.offsetParent)).fontSize")!='13px':F.append(('size',m))
            if L[0]!=L[1] or 'none' in L[0][0] or L[0][0]==L[0][1]:F.append((ph,m,L))
        F+=[e for e in errs if 'PAGEERR' in e];ctx.close()
print('FAILS',len(F),F)
