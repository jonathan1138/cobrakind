# JD Dec 15 (later): lists start A to Z, Apple in the add sheet, Top risers / fallers, hero buttons on one line,
# quieter phone header, bottom bar present on market pages, page never left frozen.
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
def key(t):
    import re
    return re.sub(r'^[^A-Za-z0-9]+','',t).lower()
import functools,locale
def cmp(a,b):
    import re
    A=re.findall(r'\d+|\D+',a);B=re.findall(r'\d+|\D+',b)
    for p,q in zip(A,B):
        if p.isdigit() and q.isdigit():
            if int(p)!=int(q):return -1 if int(p)<int(q) else 1
        elif p!=q:return -1 if p<q else 1
    return (len(A)>len(B))-(len(A)<len(B))
def az(L):
    K=[key(x) for x in L];bad=[(a,b) for a,b in zip(K,K[1:]) if cmp(a,b)>0]
    if bad:print('   out of order:',bad[:3])
    return not bad
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
SHOTS='--shots' in sys.argv
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,False,False,INIT);pg.goto(BASE);pg.wait_for_timeout(1500)
    # A to Z by default on the browse pages
    for h,sel in [('all-games','agsort'),('mall-games','agsort'),('pinball-all','pasort'),('phones-all','pnasort'),('arcade-all','arasort'),('pokemon-all','pkasort'),('cars-all','casort'),('funko-all','fasort'),('mtg-all','mtasort'),('pkmn-set-base1','pksort'),('mtg-set-lea','mtsort')]:
        go(pg,h,2600);R=pg.evaluate("s=>{const x=document.getElementById(s);return x?[x.value,x.options[0].value]:null}",sel)
        chk(R==['az','az'],f'{h}: opens A to Z, A to Z first in the menu {R}')
    for h,ids in [('mall-games',['agpub']),('pinball-all',['pag']),('arcade-all',['aramk','arabrd']),('phones-all',['pnaform','pnaos']),('pokemon-all',['pkaty']),('mtg-all',['mtaty']),('funko-all',['fax','favar'])]:
        go(pg,h,2600)
        for i in ids:
            O=pg.evaluate("i=>[...document.getElementById(i).options].map(o=>o.text.trim())",i)
            chk(len(O)>3 and az([o for o in O[1:] if not o.lower().startswith(('not ','regular only','<unknown','any ','all '))]),f'{h} #{i} A to Z: {O[:5]}')
    for h in ['makers','consoles','mconsoles','franchises','mfranchises','mpublishers','pdesigners','mgenres','pgenres','argenres','phones-types']:
        go(pg,h,2600)
        T=pg.evaluate("[...document.querySelectorAll('#app .mkgrid>.mkcard>b,#app .azsec .mkcard>b,#app section.mgrp .mgh h2')].filter(e=>e.getClientRects().length).map(e=>e.textContent.trim()).slice(0,40)")
        chk(len(T)>2 and az(T),f'{h} A to Z: {T[:5]}')
    # Top risers / fallers
    go(pg,'games',2600);H=pg.evaluate("[...document.querySelectorAll('.mph2')].map(h=>h.childNodes[0].textContent.trim())")
    chk('Top risers' in H and 'Top fallers' in H and not any('gainers' in x or 'losers' in x for x in H),'market: '+', '.join(x for x in H if 'Top' in x))
    ctx.close()
    # phones: add sheet brands, header, hero buttons, bottom bar
    for w in [390,320]:
        ctx,pg,errs=page(b,True,False,INIT);gfonts.use(pg);pg.set_viewport_size({'width':w,'height':844});pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3000)
        if w==390:
            pg.locator('.pfa.pfadd').first.click();pg.wait_for_timeout(1500);pg.locator('[data-kind="phones"]').click();pg.wait_for_timeout(2500)
            P=pg.evaluate("(()=>{const l=[...document.querySelectorAll('.mklist')].find(l=>l.querySelector('.mkgl'));return [...l.querySelectorAll('.mkrow:not(.all) b')].map(b=>b.textContent.trim())})()");G=pg.evaluate("[...document.querySelectorAll('.mklist .mkgl')].map(x=>x.textContent.trim())")
            chk('Apple phones' in P and az(P) and G==['Brands'],f'add sheet phones: {len(P)} brands A to Z, Apple in, heading {G}')
            if SHOTS:pg.evaluate("[...document.querySelectorAll('.mklist .mkrow b')].find(b=>b.textContent==='Apple phones').scrollIntoView({block:'center'})");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ks/d15b_apple.png')
            pg.locator('[data-close]').first.click();pg.wait_for_timeout(600)
            L=pg.evaluate("(()=>{const c=getComputedStyle(document.querySelector('header .logo'));return [c.fontWeight,c.fontSize,Math.round(document.querySelector('header').getBoundingClientRect().height)]})()")
            chk(L[0]=='500' and L[1]=='17px','wordmark not bold, smaller: %s'%L)
        go(pg,'games',2600)
        B=pg.evaluate("(()=>{const r=document.querySelector('.mhl>.mjrow');return [...r.children].map(b=>{const q=b.getBoundingClientRect();return [b.textContent.trim(),Math.round(q.top),b.scrollWidth<=b.clientWidth+1,getComputedStyle(b).fontSize,Math.round(q.left),Math.round(q.height),getComputedStyle(b).backgroundColor]})})()")
        chk(len(B)==3 and len({x[1] for x in B})==1 and all(x[2] for x in B),f'{w}px hero buttons on one line, nothing cut: {[x[:4] for x in B]}')
        O=[x[0] for x in sorted(B,key=lambda x:x[4])];chk(O[0]=='Post a want' and 'Join' in O[1] and O[2]=='Place a sell' and all(x[5]==32 for x in B),f'{w}px order want / Join / sell, 32px high: {O}')
        M=pg.evaluate("(()=>{const d=document.createElement('i');document.body.appendChild(d);const g=v=>{d.style.color='var('+v+')';return getComputedStyle(d).color};const r=[g('--mbuy'),g('--msell')];d.remove();return r})()")
        chk(B[0][6]==M[0] and B[1][6]==M[1],f'{w}px muted buy / sell fills {B[0][6]} {B[1][6]}')
        TB=pg.evaluate("(()=>{const t=document.getElementById('tabbar').getBoundingClientRect();const e=document.elementFromPoint(150,t.top+t.height/2);return [Math.round(t.top),!!e.closest('#tabbar')]})()")
        chk(TB[1],f'{w}px bottom bar showing on the market page {TB}')
        if SHOTS:pg.screenshot(path=f'/tmp/ks/d15b_hero_{w}.png')
        # a frozen page (a swipe cut off) puts itself back
        pg.evaluate("(()=>{const a=document.getElementById('app');document.body.classList.add('ckback');Object.assign(a.style,{position:'fixed',top:'0',left:'0',right:'0',height:innerHeight+'px',overflow:'hidden',transform:'translate3d(40px,0,0)'});document.getElementById('tabbar').style.transform='translate3d(40px,0,0)'})()")
        pg.wait_for_timeout(4200)
        F=pg.evaluate("[document.getElementById('app').getAttribute('style'),document.body.className,document.getElementById('tabbar').style.transform]")
        chk(not (F[0] or '').count('fixed') and 'ckback' not in F[1] and not F[2],f'{w}px stuck page heals: {F}')
        print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    b.close()
print('ALL PASS' if ok else 'SOME FAIL')
