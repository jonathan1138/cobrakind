# Dec 25 23:01: the post form's price field, idea 4: frame, cursor, $ beside the number; on phones the rest of the form fades while typing
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
def ok(n,v,x=''):
    global F
    if not v:F+=1;print('FAIL',n,x)
OP="[...document.querySelectorAll('.sheet.post>*,.sheet.post .pmq,.sheet.post .pmqh')].map(e=>[e.className.replace(' ffade',''),getComputedStyle(e).opacity])"
GEO="""()=>{const i=document.querySelector('#pprice'),b=i.parentElement,d=b.querySelector('span').getBoundingClientRect(),r=b.getBoundingClientRect(),c=getComputedStyle(i),k=document.createElement('canvas').getContext('2d');k.font=c.font;const t=i.value||'0',w=t.length*k.measureText('0').width,e=!i.value,x=e?r.left+parseFloat(c.paddingLeft):r.left+(r.width+12)/2-w/2;return {gap:+(x-d.right).toFixed(1),mid:+(((d.left+x+w)/2)-(r.left+r.width/2)).toFixed(1),h:r.height,y:r.y,frame:getComputedStyle(b).boxShadow,fs:c.fontSize,foc:document.activeElement===i}}"""
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        for side in('want','sell'):
            ctx,pg,errs=page(br,ph,ph,'');W=pg.wait_for_timeout;pg.goto(BASE+'#g-n64-420');W(5000)
            pg.evaluate("w=>[...document.querySelectorAll('button,a')].find(e=>e.offsetWidth&&!e.closest('[inert]')&&e.textContent.includes('Post a '+w)).click()",side);W(1200)
            for m in('light','dark'):
                T=(ph,side,m);pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",m)
                pg.locator('#pprice').fill('');pg.evaluate("document.activeElement.blur()");W(200)
                g0=pg.evaluate(GEO);ok((*T,'all bright before'),all(o=='1' for _,o in pg.evaluate(OP)))
                pg.locator('.pmode button').first.click() if pg.locator('.pmode button').count() else pg.locator('#pprice').click();W(500)
                if not pg.evaluate(GEO)['foc']:pg.locator('#pprice').click();W(300)
                g=pg.evaluate(GEO);ok((*T,'focus'),g['foc'] and '2px inset' in g['frame'],g);ok((*T,'no jump'),g['h']==g0['h'] and g['y']==g0['y'],(g0,g));ok((*T,'gap'),1<=g['gap']<=4 and abs(g['mid'])<3,g)
                o=dict(pg.evaluate(OP));ok((*T,'fade'),(o.get('pmqh small',o.get('small pmqh'))==('0.3' if ph else '1')) and o['sheethd']=='1' and o['sheetft']=='1',o)
                pg.screenshot(path=f'/tmp/pc_{int(ph)}_{side}_{m}_0.png')
                for k in('55','12345678'):
                    pg.locator('#pprice').fill('');pg.locator('#pprice').press_sequentially(k,delay=60);W(200);g=pg.evaluate(GEO)
                    ok((*T,k),g['foc'] and 1<=g['gap']<=4 and abs(g['mid'])<3 and pg.input_value('#pprice')==k,g)
                    if k=='55':pg.screenshot(path=f'/tmp/pc_{int(ph)}_{side}_{m}_1.png')
                b=pg.locator('.sheet.post .pmq button:not([disabled])').first
                if b.count():
                    v=b.get_attribute('data-q');b.click();W(300);ok((*T,'market price tap'),pg.input_value('#pprice')==v)
                pg.evaluate("document.activeElement.blur()");W(200);ok((*T,'all bright after'),all(o=='1' for _,o in pg.evaluate(OP)))
            ok((ph,side,errs),not [e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
print('FAILS',F)
