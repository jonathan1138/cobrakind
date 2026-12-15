# JD Dec 15: in Sell some / Copy to a basket, one pick gets "Sell this item" upper right (opens the sell sheet); two or more must go in a basket.
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
I=lambda r:{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1}
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[I(r) for r in ['pm:1062','pm:829','g:snes:1674']]},{'id':'zb','name':'Zelda basket','desc':'','side':'have','vis':'private','created':2,'items':[I('g:snes:1674')]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
SH='--shots' in sys.argv
ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in [True,False]:
        for light in ([False,True] if phone else [False]):
            ctx,pg,errs=page(b,phone,light,INIT);gfonts.use(pg);tag=('phone' if phone else 'desktop')+(' l' if light else ' d')
            pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3000)
            pg.evaluate("document.querySelector('[data-bkcm2]').click()");pg.wait_for_timeout(900)
            chk(pg.evaluate("!!document.querySelector('.bkcm')&&!document.querySelector('[data-cmsell]')"),f'{tag}: Sell some opens the picker, no Sell button before a pick')
            pg.evaluate("document.querySelectorAll('.bkcm [data-sppk]')[1].click()");pg.wait_for_timeout(400)
            B=pg.evaluate("(()=>{const s=document.querySelector('[data-cmsell]');if(!s)return null;const r=s.getBoundingClientRect(),h=document.querySelector('.bkcm .cmhd').getBoundingClientRect();return [s.textContent.trim(),Math.round(h.right-r.right),Math.round(r.top-h.top)]})()")
            chk(B and B[0].startswith('Sell this item'),f'{tag}: one pick shows Sell this item on the right of the picks row {B}')
            if SH:pg.screenshot(path=f"/tmp/ks/d15r_one_{tag.replace(' ','_')}.png")
            pg.evaluate("document.querySelectorAll('.bkcm [data-sppk]')[2].click()");pg.wait_for_timeout(400)
            T=pg.evaluate("[!!document.querySelector('[data-cmsell]'),(document.querySelector('.bkcm .cmhint')||{}).textContent]")
            chk(not T[0] and T[1] and 'basket' in T[1],f'{tag}: two picks hide it and say a basket is a must {T}')
            if SH and phone:pg.screenshot(path=f"/tmp/ks/d15r_two_{tag.replace(' ','_')}.png")
            pg.evaluate("document.querySelectorAll('.bkcm [data-sppk]')[2].click()");pg.wait_for_timeout(400)
            pg.evaluate("document.querySelector('[data-cmsell]').click()");pg.wait_for_timeout(2200)
            P=pg.evaluate("(()=>{const s=document.querySelector('#intm .sheet');return s&&[document.getElementById('intm').hidden,s.className,(s.querySelector('h2')||{}).textContent]})()")
            chk(P and not P[0] and 'bkcm' not in P[1] and 'post' in P[1],f'{tag}: Sell this item opens the sell sheet for it {P}')
            if SH:pg.screenshot(path=f"/tmp/ks/d15r_sell_{tag.replace(' ','_')}.png")
            print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    b.close()
print('ALL PASS' if ok else 'SOME FAIL')
