# Dec 25: the suggested buy message keeps the price part and never asks to meet
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=[]
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,ph,'');W=pg.wait_for_timeout;pg.goto(BASE+'#g-n64-420');W(4500)
        for side in 'ba':
            go(pg,'#g-n64-420',2500);pg.evaluate("s=>[...document.querySelectorAll('.dpb:not(.rvb) .dpc.'+s+'[data-dpk]')][1].click()",side);W(2200)
            pg.evaluate("s=>[...document.querySelectorAll(s==='b'?'#app [data-pa=buy]':'#app [data-pa=sell]')].filter(b=>b.offsetParent)[0].click()",side);W(1000)
            g=lambda:pg.evaluate("(document.querySelector('#intm textarea')||{}).value");a=g();pl=pg.evaluate("[...document.querySelectorAll('#intm button')].filter(b=>/^[+−–-]$/.test(b.textContent.trim())).length");b=None
            if pl:pg.evaluate("[...document.querySelectorAll('#intm button')].filter(b=>/^[−–-]$/.test(b.textContent.trim()))[0].click()");W(300);b=g()
            print(ph,side,a,'|',b);[F.append((ph,side,t)) for t in(a,b) if t is not None and 'meet' in t]
            if not a:F.append((ph,side,'no message box'))
            if side=='b' and a and not('price' in a and '$' in (b or '')):F.append((ph,'price part',a,b))
            pg.evaluate("document.getElementById('intm').hidden=true")
        F+=[e for e in errs if 'PAGEERR' in e];ctx.close()
print('FAILS',len(F),F)
