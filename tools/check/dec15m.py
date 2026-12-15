# JD Dec 15: Holdings has a List | Preview switch, Preview (the split) by default and remembered; preview actions work; docks.
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
I=lambda r:{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1}
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[I(r) for r in ['pm:1062','pm:829','g:snes:1674','g:nes:334','g:snes:1671','g:snes:340']]},
 {'id':'ww','name':'Rocky collection','desc':'','side':'want','vis':'private','created':4,'items':[I('pm:829'),I('g:snes:1887')]}]
INIT="try{localStorage.setItem('ck-colls',%s);if(!sessionStorage.getItem('d15m')){localStorage.removeItem('ck-pfview');sessionStorage.setItem('d15m','1')}}catch(e){}"%json.dumps(json.dumps(colls))
SH='--shots' in sys.argv
ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [False,True]:
        ctx,pg,errs=page(b,True,light,INIT);gfonts.use(pg);tag='l' if light else 'd'
        pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3000)
        V=pg.evaluate("[!!document.querySelector('.pfh .pfsplit'),document.querySelector('.pfh .pflist').hidden,[...document.querySelectorAll('[data-pfview]')].map(b=>b.textContent+(b.classList.contains('on')?'*':''))]")
        chk(V[0] and V[1] and V[2]==['Preview*','List'],f'{tag}: Preview by default {V}')
        G=pg.evaluate("(()=>{const l=document.querySelector('.pfsplit .bxsl').getBoundingClientRect(),v=document.querySelector('.pfsplit .bxsvw').getBoundingClientRect();return [Math.round(l.width),Math.round(v.width),document.querySelectorAll('.pfsplit .bxli').length]})()")
        chk(abs(G[0]-G[1])<=14 and G[2]==6,f'{tag}: list and preview side by side {G}')
        pg.locator('.pfsplit .bxli').nth(2).click();pg.wait_for_timeout(1300)
        on=pg.evaluate("[...document.querySelectorAll('.pfsplit .bxli')].findIndex(b=>b.classList.contains('on'))");chk(on==2,f'{tag}: rows pick previews ({on})')
        # dock the sheet: the split fills it
        pg.evaluate("scrollTo(0,document.documentElement.scrollHeight)");pg.wait_for_timeout(1200)
        D=pg.evaluate("(()=>{const h=document.querySelector('.pfw>.pfh'),sp=document.querySelector('.pfh .pfsplit');const r=h.getBoundingClientRect(),q=sp.getBoundingClientRect();return [h.classList.contains('attop'),Math.round(r.bottom),Math.round(q.bottom),Math.round(q.height)]})()")
        chk(D[0] and D[3]>250 and D[2]<=D[1]+1,f'{tag}: docked, the preview fills the sheet {D}')
        print('   dbg',pg.evaluate("(()=>{const V=document.querySelector('.pfsplit .bxsv');return [V.scrollTop,V.clientHeight,[...V.querySelectorAll('.bxpv')].map(p=>p.classList.contains('cur')),[...document.querySelectorAll('.pfsplit .bxli')].findIndex(b=>b.classList.contains('on'))]})()"))
        A=pg.evaluate("(()=>{const v=document.querySelector('.pfsplit .bxsv').getBoundingClientRect(),a=document.querySelector('.pfsplit .bxpv.cur .pfpvact').getBoundingClientRect();return [Math.round(v.bottom),Math.round(a.bottom)]})()")
        chk(A[1]<=A[0]+1,f'{tag}: docked, the chosen preview\'s buttons are in view {A}')
        if SH:pg.screenshot(path=f'/tmp/ks/d15m_docked_{tag}.png')
        # ⋯ menu in the preview
        pg.evaluate("document.querySelector('.pfsplit .bxpv.cur .pfm>summary').click()");pg.wait_for_timeout(500)
        M=pg.evaluate("[...document.querySelectorAll('#intm .pfmsb button')].map(b=>b.textContent.trim())");T=pg.evaluate("(document.querySelector('#pfms-h')||{}).textContent")
        chk(len(M)>=3 and 'Copy or move' in M,f'{tag}: ⋯ menu for {T}: {M}')
        pg.evaluate("document.querySelector('#intm .pfmsb [data-pfcopy]').click()");pg.wait_for_timeout(800)
        chk(pg.evaluate("!document.getElementById('intm').hidden&&/Copy|Move/i.test(document.getElementById('intm').innerText)"),f'{tag}: Copy or move opens from the preview')
        pg.keyboard.press('Escape');pg.wait_for_timeout(400);pg.evaluate("document.getElementById('intm').hidden=true")
        # switch to List, remembered
        pg.evaluate("scrollTo(0,0)");pg.wait_for_timeout(500);pg.locator('[data-pfview=list]').click();pg.wait_for_timeout(1200)
        L=pg.evaluate("[!!document.querySelector('.pfh .pfsplit'),document.querySelectorAll('.pfh .pflist .pfr').length]")
        chk(not L[0] and L[1]==6,f'{tag}: List shows the rows {L}')
        pg.reload();pg.wait_for_timeout(3000);chk(pg.evaluate("!document.querySelector('.pfh .pfsplit')&&document.querySelector('[data-pfview=list]').classList.contains('on')"),f'{tag}: List remembered')
        pg.locator('[data-pfview=preview]').click();pg.wait_for_timeout(1200)
        go(pg,'basket-ww',2600);chk(pg.evaluate("document.querySelectorAll('.pfh .pfsplit .bxpv').length==2&&/Would cost about/.test(document.querySelector('.pfsplit .bxpvv').textContent)"),f'{tag}: want list previews say Would cost about')
        if SH:pg.evaluate("scrollTo(0,0)");pg.wait_for_timeout(300);go(pg,'basket-mystuff',2600);pg.evaluate("document.querySelector('.pfh').scrollIntoView({block:'start'});scrollBy(0,-70)");pg.wait_for_timeout(600);pg.screenshot(path=f'/tmp/ks/d15m_{tag}.png')
        print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    b.close()
print('ALL PASS' if ok else 'SOME FAIL')
