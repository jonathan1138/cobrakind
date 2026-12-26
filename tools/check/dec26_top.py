# Dec 26 09:06: forms show the item's own picture and keep it while you type; the title field isn't redrawn per letter; the picked Market / Explore tile has the dark edge
import json
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
def ok(n,v,x=''):
    global F
    if not v:F+=1;print('FAIL',n,x)
T="(s=>{const p=document.createElement('i');p.style.color='var(--n-edge)';document.body.append(p);const c=getComputedStyle(p).color;p.remove();return [...document.querySelectorAll(s)].filter(e=>!e.closest('[inert]')&&e.offsetWidth).map(e=>[e.textContent.trim().slice(0,20),e.classList.contains('on'),getComputedStyle(e).boxShadow.includes(c)])})('.brbar a.brbrowse,.brbar .brquick a')"
SM="m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}"
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,ph,'');W=pg.wait_for_timeout;pg.goto(BASE+'#g-n64-420');W(5000)
        for a in('a','b'):
            pg.evaluate("a=>[...document.querySelectorAll('#app [data-act='+a+']')].find(e=>!e.closest('[inert]')).click()",a);W(1500)
            ok((ph,a,'picture'),pg.evaluate("!!document.querySelector('#intm .ith.got')&&!document.querySelector('#intm .ith .thumb')"))
            pg.evaluate("()=>{window.__n=document.querySelector('#intm .ith');window.__t=document.querySelector('[data-f=ptitle]')}")
            t=pg.locator('[data-f=ptitle]');t.focus();pg.keyboard.press('End');t.press_sequentially(' my title',delay=20)
            if a=='a':pg.evaluate("window.__t=document.querySelector('[data-f=ptitle]')");t.press_sequentially(' more',delay=20)
            ok((ph,a,'title kept'),pg.evaluate("window.__t===document.querySelector('[data-f=ptitle]')") and t.input_value().endswith(' more' if a=='a' else ' my title'));ok((ph,a,'preview'),pg.locator('.prow b').first.inner_text()==t.input_value().strip() or pg.locator('.prow b').first.inner_text()==t.input_value())
            pg.locator('#pprice').press_sequentially('55',delay=30);W(100);ok((ph,a,'picture kept'),pg.evaluate("window.__n===document.querySelector('#intm .ith')"))
            pg.screenshot(path=f'/tmp/tp_{int(ph)}_{a}.png');pg.evaluate("document.getElementById('intm').hidden=true");W(300)
        # another item after: never the first one's picture
        go(pg,'#g-snes-1674',3000);pg.evaluate("[...document.querySelectorAll('#app [data-act=a]')].find(e=>!e.closest('[inert]')).click()");W(1500);ok((ph,'next item'),pg.evaluate("(e=>e.dataset.ith==='g:snes:1674'&&e!==window.__n&&e.classList.contains('got'))(document.querySelector('#intm .ith'))"));pg.evaluate("document.getElementById('intm').hidden=true")
        b=pg.evaluate("(e=>{if(e)e.click();return !!e})([...document.querySelectorAll('#app [data-addcoll]')].find(e=>!e.closest('[inert]')))");W(1500)
        if b:ok((ph,'add to collection'),pg.evaluate("!!document.querySelector('#intm .ith.got')||!document.querySelector('#intm .pitem .thumb')"))
        pg.evaluate("document.getElementById('intm').hidden=true")
        for h in('#games','#all-games'):
            go(pg,h,3500)
            for m in('light','dark'):
                pg.evaluate(SM,m);W(250);r=pg.evaluate(T);ok((ph,h,m,'one picked, dark edge'),sum(x[1] for x in r)==1 and all(x[1]==x[2] for x in r),r)
                if ph:pg.screenshot(path=f'/tmp/tp_{h[1:]}_{m}.png')
        ok((ph,errs),not [e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
print('FAILS',F)
