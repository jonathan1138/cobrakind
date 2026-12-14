# Functional checks for the arcade market. Prints PASS/FAIL lines and a final count.
import sys,json
sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
R=[]
def ok(c,msg):R.append(('PASS' if c else 'FAIL')+' '+msg)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in (False,True):
        tag='phone' if phone else 'desk'
        ctx,pg,errs=page(b,phone,False)
        pg.goto(BASE);pg.wait_for_timeout(1200)
        # 1. no jump: This market -> Reviews on three item pages (one kit system with two formats)
        for h in ['#arc-pacman','#arc-sf2','#arc-mslug']:
            go(pg,h,1800)
            meas="()=>{const q=s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return [Math.round(r.top+scrollY),Math.round(r.height)]};return {book:q('.w>.book'),sw:q('.modesw'),figs:q('.figs')}}"
            a=pg.evaluate(meas)
            pg.evaluate("()=>{const b=[...document.querySelectorAll('.modesw [data-mode=ratings]')].find(e=>e.offsetParent);b&&b.click()}");pg.wait_for_timeout(1300)
            c=pg.evaluate(meas)
            top=lambda x:{k:(v[0] if v else None) for k,v in x.items()}
            ok(top(a)==top(c) and a['book'] is not None,f'{tag} {h} nothing above the board moves {top(a)} -> {top(c)}')
            ok('reviews' in pg.evaluate('location.hash') or pg.query_selector('.w.rt') is not None,f'{tag} {h} reviews mode on')
        # 2. format chips change the price
        go(pg,'#arc-pacman-market',1500)
        f0=pg.inner_text('.figs')
        pg.evaluate("()=>{const b=document.querySelector('.gpcur [data-ed=\"2\"]')||document.querySelector('[data-ed=\"2\"]');b&&b.click()}");pg.wait_for_timeout(1000)
        f1=pg.inner_text('.figs');ok(f0!=f1,f'{tag} Board only changes the figures ({f0.split(chr(10))[1] if chr(10) in f0 else f0[:20]} -> {f1.split(chr(10))[1] if chr(10) in f1 else f1[:20]})')
        # 3. post a want from the arcade home: the finder opens, search, pick, post sheet opens
        go(pg,'#arcade',2200)
        dk=pg.query_selector('[data-deal="a"]')
        if dk:
            pg.evaluate("()=>document.querySelector('[data-deal=\"a\"]').click()");pg.wait_for_timeout(900)
            ok(pg.query_selector('#intm #fdq') is not None,f'{tag} arcade finder opens')
            pg.fill('#intm #fdq','donkey kong');pg.wait_for_timeout(500)
            first=pg.query_selector('#intm [data-ark]')
            ok(first is not None and 'Donkey Kong' in first.inner_text(),f'{tag} finder finds Donkey Kong: {first.inner_text()[:40] if first else None}')
            if first:first.click();pg.wait_for_timeout(900)
            ok(pg.query_selector('#intm .sheet.post') is not None and 'Donkey Kong' in pg.inner_text('#intm'),f'{tag} post sheet opens for the picked game')
            pg.evaluate("()=>{const b=document.querySelector('#intm [data-close]');if(b)b.click()}");pg.wait_for_timeout(300)
        else: ok(False,f'{tag} no deal button on arcade home')
        ctx.close()
    # 4. watchlist and basket refs, search, admin (desktop)
    ctx,pg,errs=page(b,False,False)
    pg.goto(BASE);pg.wait_for_timeout(1200)
    go(pg,'#arc-galaga',1800)
    pg.evaluate("()=>{const b=document.querySelector('[data-wl]');b&&b.click()}");pg.wait_for_timeout(700)
    go(pg,'#watchlist',2200)
    ok('Galaga' in pg.inner_text('#app'),'watchlist shows Galaga after adding it')
    pg.evaluate("()=>{const c=JSON.parse(localStorage.getItem('ck-colls')||'[]');c.unshift({id:'tarc',name:'Arcade test',desc:'',vis:'private',side:'have',items:[{ref:'arc:dkong',cond:2,note:'',added:Date.now()},{ref:'arc:tron',cond:2,note:'',added:Date.now()}],created:Date.now()});localStorage.setItem('ck-colls',JSON.stringify(c))}")
    pg.reload();pg.wait_for_timeout(1200);go(pg,'#basket-tarc',2800)
    t=pg.inner_text('#app');ok('Donkey Kong' in t and 'Tron' in t,'basket page shows arcade items')
    go(pg,'#search',1500);pg.fill('#srq','robotron');pg.wait_for_timeout(900)
    ok('Robotron' in pg.inner_text('#srout'),'site search finds Robotron')
    go(pg,'#admin-images',2500);t=pg.inner_text('#app')
    ok('Arcade machines' in t,'images report has an Arcade row')
    go(pg,'#admin-arcade',2500);ok(pg.query_selector('.admrow') is not None,'arcade admin image page lists games')
    go(pg,'#m-live',2000);ok('Arcade' in pg.inner_text('#app'),'Live markets lists Arcade')
    for h in ['#arcade-all','#armakers','#armk-capcom','#argenres','#areras','#arseries']:
        go(pg,h,1500);ok(len(pg.inner_text('#app'))>400,f'{h} renders')
    ok(not [e for e in errs if 'ERR_FAILED' not in e],f'no page errors on desktop run (Google Fonts is blocked in tests)')
    ctx.close();b.close()
print('\n'.join(R));print('PASSED',sum(r.startswith('PASS') for r in R),'of',len(R))
