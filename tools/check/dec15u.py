# JD Dec 15: pull-up sheets on desktop, with the menu switch on (it is off by default). The wheel lifts the sheet first (even over its lists), docks it under the header,
# then its lists scroll; wheel up at a list's top lowers it again.
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
I=lambda r:{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1}
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[I(r) for r in ['pm:1062','pm:829','g:snes:1674','g:nes:334','g:snes:1671','g:snes:340','g:nes:2093','g:snes:1887']]},
 {'id':'zb','name':'Zelda basket','desc':'','side':'have','vis':'sale','sale':{'mode':'pieces','price':'set'},'created':2,'items':[I('g:snes:1674'),I('g:nes:334')]},
 {'id':'ww','name':'Rocky collection','desc':'','side':'want','vis':'private','created':4,'items':[I('pm:829')]}]
now=int(time.time()*1000)
watch=[{'ref':r,'c':1,'e':0,'at':now-k*1000,'t':''} for k,r in enumerate(['pm:1062','pm:829','pm:852','g:snes:1674','g:nes:334','g:snes:1671','g:snes:340','g:nes:2093','g:snes:1887','pm:4683','g:genesis:901','g:nes:265'])]
INIT="try{localStorage.setItem('ck-deskcards','1');localStorage.setItem('ck-colls',%s);localStorage.setItem('ck-watch',%s)}catch(e){}"%(json.dumps(json.dumps(colls)),json.dumps(json.dumps(watch)))
SH='--shots' in sys.argv
ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
S="""(()=>{const s=document.querySelector('.book.gbk')||document.querySelector('#band.mpband .hotb.mpb')||document.querySelector('.pfw>.pfh');if(!s)return null;const r=s.getBoundingClientRect(),h=document.querySelector('body>header').getBoundingClientRect();
 return {top:+r.top.toFixed(1),hb:+h.bottom.toFixed(1),attop:s.classList.contains('attop'),y:Math.round(scrollY),max:Math.round(document.documentElement.scrollHeight-innerHeight),bot:Math.round(r.bottom),vh:innerHeight}})()"""
PAGES=[('basket-mystuff','.pfh .pfsplit .bxsl'),('baskets','.pug .pfscroll'),('watchlist','.pug .pfscroll'),('me-posts','.pug .pfscroll'),('basket-b1','.pubx .bxsl'),('games','.hotb.mpb .mppanel')]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [False,True]:
        ctx,pg,errs=page(b,False,light,INIT);gfonts.use(pg);pg.set_viewport_size({'width':1280,'height':800});tag='l' if light else 'd'
        for h,lst in PAGES:
            pg.goto(BASE+'#'+h);pg.wait_for_timeout(3500);R=pg.evaluate(S)
            chk(R and not R['attop'] and R['top']>R['hb']+20,f'{tag} {h}: a card sits on the page at rest {R and R["top"]}')
            # wheel over the card's own list while it is still low: the page goes up first
            box=pg.evaluate("(s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,Math.min(innerHeight-30,Math.max(r.top+20,innerHeight-60))]})",lst)
            pg.mouse.move(*(box or [640,700]))
            for i in range(30):
                pg.mouse.wheel(0,120);pg.wait_for_timeout(40)
                if pg.evaluate(S)['attop']:break
            pg.wait_for_timeout(900);R=pg.evaluate(S)
            chk(R['attop'] and R['hb']-.5<=R['top']<R['hb']+1.5 and R['y']==R['max'],f"{tag} {h}: the wheel lifts it and it docks under the header {R['top']}/{R['hb']} (page {R['y']}/{R['max']})")
            if SH:pg.screenshot(path=f'/tmp/ks/d15u_{h}_{tag}.png')
            sc=pg.evaluate("(s=>{const e=document.querySelector(s);if(!e)return null;let n=e;while(n&&!(n.scrollHeight>n.clientHeight+4&&/(auto|scroll)/.test(getComputedStyle(n).overflowY)))n=n.parentElement;return n&&n!==document.documentElement&&n!==document.body?[n.className.slice(0,30),n.scrollHeight-n.clientHeight]:null})",lst)
            if sc:
                pt=pg.evaluate("(s=>{const e=document.querySelector(s);const r=e.getBoundingClientRect();return [r.left+r.width/2,Math.max(r.top+40,Math.min(r.bottom-40,(r.top+r.bottom)/2))]})",lst)
                pg.mouse.move(*pt);t0=pg.evaluate("(s=>{let n=document.querySelector(s);while(n&&!(n.scrollHeight>n.clientHeight+4&&/(auto|scroll)/.test(getComputedStyle(n).overflowY)))n=n.parentElement;window.__sc=n;return n.scrollTop})",lst)
                for i in range(3):pg.mouse.wheel(0,120);pg.wait_for_timeout(60)
                pg.wait_for_timeout(500);t1=pg.evaluate("window.__sc.scrollTop");R=pg.evaluate(S)
                chk(t1>t0+30 and R['attop'],f'{tag} {h}: docked, the wheel scrolls its list ({sc[0]} {t0}→{t1})')
                for i in range(12):pg.mouse.wheel(0,-150);pg.wait_for_timeout(50)
                pg.wait_for_timeout(1200);R=pg.evaluate(S)
                chk(pg.evaluate("window.__sc.scrollTop")==0 and not R['attop'] and R['y']<R['max']-40,f"{tag} {h}: wheel up past the list's top lowers the card (page {R['y']}/{R['max']})")
        print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    b.close()
print('ALL PASS' if ok else 'SOME FAIL')
