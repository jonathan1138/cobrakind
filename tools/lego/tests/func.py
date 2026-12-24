# LEGO: search, finder, watchlist, admin, theme, minifigure, reviews. CKROOT = the copy to test.
import sys,os
sys.path+=['/home/claude/cobrakind/tools/check/l2sheet','/home/claude/cobrakind/tools/check']
os.environ.setdefault('CKROOT','/home/claude/cobrakind')
from harness import *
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
        inp=pg.locator('#app input[type=search], #app input').first;inp.fill('millennium falcon');pg.wait_for_timeout(3000)
        ok('LEGO' in pg.inner_text('#app'),tag+' site search finds LEGO sets')
        go(pg,'#lego',2500)
        pg.evaluate("()=>document.querySelector('#app [data-deal=a]').click()");pg.wait_for_timeout(1500)  # (Dec 24) the market home has no Post buttons now; posting starts from the finder
        ok('Find the LEGO' in pg.inner_text('body'),tag+' the want finder opens: LEGO finder')
        pg.locator('#fdq').fill('75192');pg.wait_for_timeout(2000);ok('Millennium Falcon' in pg.inner_text('#fdres'),tag+' finder finds 75192')
        pg.keyboard.press('Escape');pg.wait_for_timeout(400)
        go(pg,'#lgs-75192-1',2500);tx=pg.inner_text('#app');ok('Millennium Falcon' in tx and '7,541' in tx,tag+' set page shows name and pieces')
        w=pg.locator('#app [data-wl]:visible').first;w.click();pg.wait_for_timeout(1200)
        go(pg,'#watchlist',2500);ok('Millennium Falcon' in pg.inner_text('#app'),tag+' watchlist shows the set')
        go(pg,'#lgf-fig-000238',2500);ok('Boba Fett' in pg.inner_text('#app'),tag+' minifigure page')
        go(pg,'#legoth-375',2000);ok('Star Wars' in pg.inner_text('#app'),tag+' theme page')
        go(pg,'#admin-images',2500);ok('LEGO sets and minifigures' in pg.inner_text('#app'),tag+' admin images lists LEGO')
        go(pg,'#lgs-75192-1-reviews',2000);ok('recommend' in pg.inner_text('#app').lower(),tag+' reviews mode')
        go(pg,'#m-items',2000);ok('LEGO' in pg.inner_text('#app'),tag+' Collectibles lists LEGO')
        perr=[e for e in errs if 'PAGEERR' in e];ok(not perr,tag+' no page errors '+str(perr[:2]))
        ctx.close()
    b.close()
print('FAILS',len(F))
