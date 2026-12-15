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
            B=pg.evaluate("(()=>{const s=document.querySelector('[data-cmsell]');if(!s)return null;const w=s.closest('.trpkw'),row=w&&w.querySelector('.trpk.on'),r=s.getBoundingClientRect(),q=row.getBoundingClientRect(),v=row.querySelector('.trv');return [s.textContent.trim(),!!row,Math.round(q.right-r.right),r.top>q.top&&r.bottom<q.bottom,getComputedStyle(v).visibility,row.querySelector('.trtx small').textContent]})()")
            chk(B and B[0].startswith('Sell') and B[1] and abs(B[2])<=2 and B[3] and B[4]=='hidden' and '$' in B[5],f'{tag}: one pick puts Sell in its own row where the price was (price moves under the name) {B}')
            chk(pg.evaluate("document.querySelectorAll('.bkcm .cmhd [data-cmsell]').length==0"),f'{tag}: no Sell up in the picks header')
            if SH:pg.screenshot(path=f"/tmp/ks/d15r_one_{tag.replace(' ','_')}.png")
            pg.evaluate("document.querySelectorAll('.bkcm [data-sppk]')[2].click()");pg.wait_for_timeout(400)
            T=pg.evaluate("[!!document.querySelector('[data-cmsell]'),(document.querySelector('.bkcm .cmhint')||{}).textContent]")
            C=pg.evaluate("(()=>{const p=document.querySelector('.bkcm .cmhd>.plab');const b=p.querySelector('b');return [p.textContent.trim(),getComputedStyle(p).fontWeight,getComputedStyle(p).color,b&&getComputedStyle(b).backgroundColor]})()")
            chk(C[0]=='2 items picked' and int(C[1])>=700 and C[3] and C[3]!='rgba(0, 0, 0, 0)',f'{tag}: the picked count is bold and coloured {C}')
            if SH and phone:pg.screenshot(path=f"/tmp/ks/d15r_cnt_{tag.replace(' ','_')}.png")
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
