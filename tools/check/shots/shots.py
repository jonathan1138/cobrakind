# Dec 17: whole-app screenshot baseline. python3 shots.py <outdir> [phone|desk] ; then cmp.py <a> <b>
import sys,os;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True);ONLY=sys.argv[2] if len(sys.argv)>2 else '';PICK=sys.argv[3].split(',') if len(sys.argv)>3 else None
CLK=lambda sel:f"(()=>{{const e=document.querySelector('{sel}');if(e)e.click()}})()"
S=[('home','#home',None,0),('home_mid','#home',None,900),('games','#games',None,0),('games_board','#games',None,520),
   ('games_top','#games',CLK('body>#app [data-mpt=top]'),520),('games_trends','#games',CLK('body>#app [data-mpt=st]'),520),('games_lots','#games',CLK('body>#app [data-mpt=lots]'),520),('games_rv','#games',CLK('body>#app [data-mpt=rv]'),520),
   ('arcade','#arcade',None,0),('pinball','#pinball',None,300),('cars','#cars',None,0),('funko','#funko',None,0),('mtg','#mtg',None,0),('pokemon','#pokemon',None,0),('phones','#phones',None,0),('jobs','#jobs',None,0),
   ('arcade_all','#arcade-all',None,0),('cars_all','#cars-all',None,0),('pmakers','#pmakers',None,0),('mtg_sets','#mtg-sets',None,0),
   ('item','#g-snes-1674',None,0),('item_mid','#g-snes-1674',None,700),('item_rv','#g-snes-1674-reviews',None,0),
   ('listing','#g-snes-1674',"(()=>{const e=document.querySelectorAll('body>#app .dpb [data-dpk]')[1];if(e)e.click()})()",0),
   ('listing_mid','#g-snes-1674',"(()=>{const e=document.querySelectorAll('body>#app .dpb [data-dpk]')[1];if(e)e.click()})()",600),
   ('baskets','#baskets',None,0),('basket','#basket-b2',None,0),('basket_mid','#basket-b2',None,700),
   ('messages','#messages',None,0),('watchlist','#watchlist',None,0),('search','#search',None,0),('me','#me',None,0),('me_posts','#me-posts',None,0),('me_deals','#me-deals',None,0),('me_saved','#me-saved',None,0),
   ('profile','#u-tom-w',None,0),('welcome','#welcome',None,0),('newmkt','#new-market',None,0),('admin','#admin',None,0),
   ('drawer','#home',CLK('#hamb'),0),('join','#arcade',CLK('body>#app .bjoin button')+';0',0),('msgsheet','#g-snes-1674',"(()=>{const e=document.querySelectorAll('body>#app .dpb [data-dpk]')[1];if(e)e.click();setTimeout(()=>{const m=document.querySelector('body>#app [data-pa=dm]');if(m)m.click()},1500)})()",0)]
FREEZE="""(()=>{const s=document.createElement('style');s.textContent='*,*::before,*::after{animation-play-state:paused!important;caret-color:transparent!important}';document.head.appendChild(s)})()"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in ([True,False] if not ONLY else [ONLY=='phone']):
        for light in [False,True]:
            ctx,pg,errs=page(b,ph,light,"Date.now=(()=>{const t=1797500000000;let k=0;return()=>t+(k++)})();Math.random=(()=>{let x=7;return()=>(x=(x*16807)%2147483647)/2147483647})()");gfonts.use(pg)
            if not ph:pg.set_viewport_size({'width':1280,'height':900})
            pg.goto(BASE+'#home');pg.wait_for_timeout(2500)
            for n,h,js,y in S:
                if PICK and n not in PICK:continue
                try:
                    pg.goto(BASE+'#home');pg.wait_for_timeout(300);go(pg,h,2600)
                    if js:pg.evaluate(js);pg.wait_for_timeout(2200)
                    if y:pg.evaluate(f"scrollTo(0,{y})");pg.wait_for_timeout(1300)
                    pg.screenshot(path=f"{OUT}/{'p' if ph else 'd'}{'l' if light else 'k'}_{n}.png")
                except Exception as e:print('fail',n,e)
            print(('phone' if ph else 'desk'),light,[e for e in errs if 'ERR_FAILED' not in e][:5],flush=True);ctx.close()
    b.close()
