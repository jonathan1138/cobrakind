# Coins and Bullion: search, finder, watchlist, admin, series, sizes, reviews. CKROOT = the copy to test.
import sys,os
sys.path+=['/home/claude/cobrakind/tools/check/l2sheet','/home/claude/cobrakind/tools/check']
os.environ.setdefault('CKROOT','/home/claude/cobrakind')
from harness import *
import json as _j
MORGAN=next(i for i,x in enumerate(_j.load(open(os.environ['CKROOT']+'/data/coins.json'))['s']) if x[0]=='Morgan dollar')
from playwright.sync_api import sync_playwright
F=[]
def ok(c,m):
    print(('PASS ' if c else 'FAIL ')+m);(None if c else F.append(m))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in (False,True):
        ctx,pg,errs=page(b,phone,False);pg.goto(BASE+'#home');pg.wait_for_timeout(2500)
        tag='phone' if phone else 'desk'
        go(pg,'#search',1500)
        inp=pg.locator('#app input[type=search], #app input').first;inp.fill('1893-S morgan');pg.wait_for_timeout(3000)
        ok('1893-S Morgan dollar' in pg.inner_text('#app'),tag+' site search finds 1893-S Morgan')
        go(pg,'#coins',2500)
        pg.evaluate("()=>document.querySelector('#app [data-deal=a]').click()");pg.wait_for_timeout(1500)  # (Dec 24) the market home has no Post buttons now; posting starts from the finder
        ok('Find the coin' in pg.inner_text('body'),tag+' the want finder opens: coin finder')
        pg.locator('#fdq').fill('1909-s vdb');pg.wait_for_timeout(2000);ok('1909-S Lincoln Wheat cent' in pg.inner_text('#fdres'),tag+' finder finds 1909-S VDB')
        pg.keyboard.press('Escape');pg.wait_for_timeout(400)
        go(pg,'#cn-morgan-dollar-1893s',2500);tx=pg.inner_text('#app');ok('1893-S Morgan dollar' in tx and '100,000' in tx and 'San Francisco' in tx,tag+' coin page shows title, mintage, mint')
        w=pg.locator('#app [data-wl]:visible').first;w.click();pg.wait_for_timeout(1200)
        go(pg,'#watchlist',2500);ok('1893-S Morgan' in pg.inner_text('#app'),tag+' watchlist shows the coin')
        go(pg,f'#coinser-{MORGAN}',2000);tx=pg.inner_text('#app');ok('Morgan dollar' in tx and '1890s' in tx,tag+' series page by decade')
        go(pg,'#coins-all',2000);pg.locator('#cnaq').fill('1916-d');pg.wait_for_timeout(1200);ok('1916-D Buffalo nickel' in pg.inner_text('#cnares'),tag+' all coins search 1916-D')
        go(pg,'#bu-american-gold-eagle-2026',2500);tx=pg.inner_text('#app');ok('American Gold Eagle' in tx and '1/10 oz' in tx,tag+' bullion page lists sizes')
        go(pg,'#bullion-all',2000);ok('Sample spot' in pg.inner_text('#app'),tag+' all bullion shows sample spot')
        go(pg,'#admin-images',6000);ok('Coins and bullion' in pg.inner_text('#app'),tag+' admin images lists coins')
        go(pg,'#cn-morgan-dollar-1893s-reviews',3500);ok('recommend' in pg.inner_text('#app').lower(),tag+' reviews mode')
        go(pg,'#m-items',2000);t=pg.inner_text('#app');ok('Coins' in t and 'Bullion' in t,tag+' Collectibles lists Coins and Bullion')
        perr=[e for e in errs if 'PAGEERR' in e];ok(not perr,tag+' no page errors '+str(perr[:2]))
        ctx.close()
    b.close()
print('FAILS',len(F))
