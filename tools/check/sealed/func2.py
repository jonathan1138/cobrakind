import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
def chk(n,c):
    global F;print(('ok  ' if c else 'FAIL'),n);F+=not c
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,'');gfonts.use(pg);pg.set_viewport_size({'width':420,'height':912})
    def links():return pg.evaluate("[...document.querySelectorAll('.brquick a b')].map(b=>b.textContent)")
    def sw(k,v):pg.evaluate(f"document.querySelector('[data-xs=\"{k}:{v}\"]').click()");pg.wait_for_timeout(300)
    for home,k,lab in [('#pokemon','pokemon',['Cards','Sets','All']),('#mtg','mtg',['Cards','Sets','All']),('#games','retro',['Games','Hardware','All']),('#modern','modern',['Games','Hardware','All']),('#funko','funko',['Pops','Other lines','All'])]:
        pg.goto(BASE+home);pg.wait_for_timeout(3000)
        L=pg.evaluate("[...document.querySelectorAll('.xsw button')].map(b=>b.textContent)");chk(f'{home} switch {L}',L==lab)
        a=links();sw(k,'item');i=links();sw(k,'box');x=links();print('  all',a,'\n  item',i,'\n  box',x)
        chk(f'{home} all = item+box',a==i+x and len(a)>len(i))
        sw(k,'all')
    # Pokémon All link to booster boxes preset
    pg.goto(BASE+'#pokemon');pg.wait_for_timeout(2500)
    pg.evaluate("[...document.querySelectorAll('.brquick a')].find(a=>a.querySelector('b').textContent==='Booster boxes').click()");pg.wait_for_timeout(2500)
    chk('pk booster boxes preset',pg.evaluate("location.hash==='#pokemon-sealed'&&document.querySelector('[data-pkk].on').textContent==='Booster boxes'"))
    pg.evaluate("[...document.querySelectorAll('.brquick a')].find(a=>a.querySelector('b').textContent==='Tins').click()");pg.wait_for_timeout(2000)
    chk('pk tins same page',pg.evaluate("document.querySelector('[data-pkk].on').textContent==='Tins'&&document.querySelector('.brquick a.on b').textContent==='Tins'"))
    # MTG
    pg.goto(BASE+'#mtg-sealed');pg.wait_for_timeout(3500)
    chk('mtg sealed page',pg.evaluate("document.querySelectorAll('.pkssec').length>5"))
    pg.goto(BASE+'#mtg-set-dsk');pg.wait_for_timeout(3500)
    chk('mtg set tabs',pg.evaluate("document.querySelectorAll('[data-mtt]').length===2"))
    pg.evaluate("document.querySelector('[data-mtt=\"sealed\"]').click()");pg.wait_for_timeout(500)
    chk('mtg sealed tab',pg.evaluate("!document.querySelector('#mtsealed').hidden&&document.querySelectorAll('#mtsealed .pksecard').length>5"))
    h=pg.evaluate("document.querySelector('#mtsealed .pksecard').getAttribute('href')");pg.goto(BASE+h);pg.wait_for_timeout(3500)
    chk('mtse page '+h,pg.evaluate("!!document.querySelector('.ghead h1')&&document.querySelector('.crumb').innerText.includes('Duskmourn')"))
    pg.evaluate("document.querySelector('[data-pkin]').click()");pg.wait_for_timeout(500)
    chk('mtse inside',pg.evaluate("!document.querySelector('#intm').hidden"))
    pg.evaluate("document.querySelector('#intm [data-close]').click()")
    pg.evaluate("document.querySelector('[data-wl]').click()");pg.wait_for_timeout(800)
    pg.goto(BASE+'#watchlist');pg.wait_for_timeout(3500)
    chk('watchlist mtse',pg.evaluate("[...document.querySelectorAll('#app a')].some(a=>(a.getAttribute('href')||'').startsWith('"+h+"'))"))
    pg.goto(BASE+'#search');pg.wait_for_timeout(2500);pg.fill('#srq','duskmourn collector booster display');pg.wait_for_timeout(3000)
    r=pg.evaluate("[...document.querySelectorAll('#srout a')].slice(0,5).map(a=>a.innerText.replace(/\\s+/g,' ').slice(0,80))");print(r);chk('search mtse',any('Magic sealed' in x for x in r))
    # games preset consoles
    pg.goto(BASE+'#games');pg.wait_for_timeout(3000)
    pg.evaluate("[...document.querySelectorAll('.brquick a')].find(a=>a.querySelector('b').textContent==='Consoles').click()");pg.wait_for_timeout(3000)
    chk('games consoles',pg.evaluate("location.hash==='#all-games'&&document.querySelector('[data-agk].on').dataset.agk==='consoles'&&document.querySelector('.brquick a.on b').textContent==='Consoles'"))
    pg.evaluate("[...document.querySelectorAll('.brquick a')].find(a=>a.querySelector('b').textContent==='All games').click()");pg.wait_for_timeout(3000)
    chk('games back to games',pg.evaluate("document.querySelector('[data-agk].on').dataset.agk==='games'&&document.querySelector('.brquick a.on b').textContent==='All games'"))
    pg.goto(BASE+'#pkse-704190');pg.wait_for_timeout(3000);chk('pkse still',pg.evaluate("!!document.querySelector('.ghead h1')"))
    pg.goto(BASE+'#pkmn-set-sv3pt5');pg.wait_for_timeout(3000);chk('pk set',pg.evaluate("document.querySelectorAll('[data-pkt]').length===3"))
    E2=[e for e in errs if 'ERR_FAILED' not in e];print('errors',E2[:5]);F+=len(E2)
    ctx.close();b.close()
print('FAILS',F)
