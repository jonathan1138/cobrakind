# Dec 19 (JD): phones, a market's Reviews tab is one list. Positive / Negative buttons on top pick the list, Write a review under them;
# a card opens the whole review. Light and dark. Pictures /tmp/simp/rv1_*.png
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
def chk(c,m):
    global F
    if not c:F+=1;print('  FAIL',m)
TAB="(()=>{const t=[...document.querySelectorAll('#app button,#app a')].find(x=>x.textContent.trim()==='Reviews');t&&t.click()})()"
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (True,False):
        tag='l' if light else 'k';ctx,pg,errs=page(br,True,light,INIT);gfonts.use(pg)
        pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#games',3000);pg.evaluate(TAB);pg.wait_for_timeout(2000)
        S="(()=>({tabs:[...document.querySelectorAll('#app .mprvsw button')].map(b=>b.textContent+(b.classList.contains('on')?'*':'')),cards:[...document.querySelectorAll('#app .mprv1')].map(c=>c.className.split(' ')[1]),write:!!document.querySelector('#app .mprv1w [data-mpgo=rate]'),two:!!document.querySelector('#app .mprvb2')}))()"
        a=pg.evaluate(S);pg.evaluate("document.querySelector('#app .mprvsw').scrollIntoView({block:'start'});scrollBy(0,-90)");pg.wait_for_timeout(400);pg.screenshot(path=f'/tmp/simp/rv1_{tag}_pos.png')
        pg.evaluate("document.querySelector('#app [data-mprvs=u]').click()");pg.wait_for_timeout(1500);b=pg.evaluate(S)
        pg.evaluate("document.querySelector('#app .mprvsw').scrollIntoView({block:'start'});scrollBy(0,-90)");pg.wait_for_timeout(400);pg.screenshot(path=f'/tmp/simp/rv1_{tag}_neg.png')
        pg.evaluate("document.querySelector('#app .mprv1').click()");pg.wait_for_timeout(1200)
        op=pg.evaluate("!document.querySelector('#intm').hidden&&/review/i.test(document.querySelector('#intm').innerText)")
        print(tag,a['tabs'],len(a['cards']),set(a['cards']),'->',b['tabs'],len(b['cards']),set(b['cards']),'open',op)
        chk(a['write'] and not a['two'] and set(a['cards'])=={'g'} and set(b['cards'])=={'u'} and b['tabs'][1].endswith('*') and op,f'{tag}')
        e=[x for x in errs if 'ERR_FAILED' not in x];chk(not e,f'{tag} errors {e[:2]}');ctx.close()
    br.close()
print('FAILS',F)
