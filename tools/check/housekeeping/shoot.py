# Visual regression: screenshot many pages and states into OUT dir. Usage: shoot.py OUTDIR
import sys,os,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True)
SEED=open('/home/claude/cobrakind/tools/check/l2sheet/seed_deal_chat.js').read()+"""try{localStorage.setItem('ck-deals',JSON.stringify([{id:9,role:'seller',with:{n:'Rosa V.',ini:'RV',ac:'#8C5B5B'},price:13060,step:1,item:{t:'Medieval Madness',title:'Medieval Madness',href:'#pm-852'},ts:1765400000000,log:[]}]))}catch(e){}
Date.now=()=>1765500000000;Math.random=(()=>{let a=7;return()=>{a=(a*16807)%2147483647;return a/2147483647}})();"""
PAGES=['#welcome','#home','#m-items','#m-vehicles','#games','#modern','#pinball','#funko','#cars','#arcade','#phones','#pokemon','#mtg','#fx-minis','#cat-watches',
 '#pm-852-market','#pm-852-reviews','#g-snes-1502-market','#g-switch2-86-market','#pm-20-market','#car-ford-mustang-market',
 '#all-games','#makers','#pmakers','#phones-brands','#search','#watchlist','#baskets','#messages','#me-deals','#me-favorites','#me-posts','#me-profile','#deal-9','#u-rosa-v','#jobs','#m-community','#admin']
TABS=[('#funko','top'),('#funko','st'),('#funko','rv'),('#games','top')]
def run(b,phone,light,tag):
    ctx,pg,errs=page(b,phone,light,SEED)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    shots=[(h,None) for h in PAGES]+TABS
    for h,t in shots:
        go(pg,h,1600)
        if t:pg.evaluate(f"(()=>{{const b=document.querySelector('[data-mpt={t}]');if(b)b.click()}})()");pg.wait_for_timeout(900)
        pg.evaluate("scrollTo(0,0)");pg.wait_for_timeout(250)
        name=f"{tag}_{h[1:]}{'_'+t if t else ''}"
        pg.screenshot(path=f'{OUT}/{name}.png',full_page=not phone)
        if phone:
            pg.evaluate("scrollTo(0,700)");pg.wait_for_timeout(400);pg.screenshot(path=f'{OUT}/{name}_s.png')
    # a few overlays
    go(pg,'#me-favorites',1500)
    if pg.evaluate("!!document.querySelector('[data-mfopen]')"):pg.evaluate("document.querySelector('[data-mfopen]').click()");pg.wait_for_timeout(1000);pg.screenshot(path=f'{OUT}/{tag}_finder.png');pg.evaluate("document.querySelector('#intm [data-close]').click()")
    go(pg,'#funko',1800)
    if pg.evaluate("!!document.querySelector('[data-mptoprv]')"):pg.evaluate("document.querySelector('[data-mptoprv]').click()");pg.wait_for_timeout(800);pg.screenshot(path=f'{OUT}/{tag}_review.png')
    go(pg,'#g-switch2-86-market',2000)
    if pg.evaluate("!!document.querySelector('#app .chipddb')"):pg.evaluate("document.querySelector('#app .chipddb').click()");pg.wait_for_timeout(600);pg.screenshot(path=f'{OUT}/{tag}_condmenu.png')
    json.dump([e for e in errs if 'ERR_FAILED' not in e],open(f'{OUT}/{tag}_errs.json','w'))
    ctx.close()
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone,light,tag in [(True,False,'pd'),(True,True,'pl'),(False,False,'dd')]:run(b,phone,light,tag)
    b.close()
print('done',len(os.listdir(OUT)))
