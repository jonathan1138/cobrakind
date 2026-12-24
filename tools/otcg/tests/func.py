# Other TCGs: search, finder, watchlist, basket ref, admin, reviews. CKROOT = the copy to test.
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
        inp=pg.locator('#app input[type=search], #app input').first;inp.fill('blue-eyes white dragon');pg.wait_for_timeout(3000)
        ok('Yu-Gi-Oh!' in pg.inner_text('#app'),tag+' site search finds Yu-Gi-Oh! cards')
        go(pg,'#otcg',2500)
        pg.evaluate("()=>document.querySelector('#app [data-deal=a]').click()");pg.wait_for_timeout(1500)  # (Dec 24) the market home has no Post buttons now; posting starts from the finder
        t=pg.inner_text('body');ok('Find the card' in t,tag+' the want finder opens: card finder')
        q=pg.locator('#fdq');q.fill('dark magician');pg.wait_for_timeout(2500)
        ok('Dark Magician' in pg.inner_text('#fdres'),tag+' finder searches Yu-Gi-Oh! cards')
        pg.keyboard.press('Escape');pg.wait_for_timeout(400)
        go(pg,'#ot-yugioh-21792',2500)
        tx=pg.inner_text('#app');ok('Blue-Eyes White Dragon' in tx and 'LOB-001' in tx,tag+' card page shows name and number')
        w=pg.locator('#app [data-wl]:visible').first;w.click();pg.wait_for_timeout(1200)
        go(pg,'#watchlist',2500);ok('Blue-Eyes' in pg.inner_text('#app'),tag+' watchlist shows Blue-Eyes White Dragon')
        go(pg,'#admin-images',2500);ok('Other TCGs' in pg.inner_text('#app'),tag+' admin images lists the market')
        go(pg,'#tcgset-yugioh-24808',2000);ok('Chase cards' in pg.inner_text('#app') or 'card' in pg.inner_text('#app'),tag+' set page')
        go(pg,'#ot-yugioh-21792-reviews',2000);ok('recommend' in pg.inner_text('#app').lower(),tag+' reviews mode')
        go(pg,'#ot-yugioh-530853',2000);ok('sealed' in pg.inner_text('#app').lower(),tag+' sealed product page')
        go(pg,'#m-items',2000);ok('Other TCGs' in pg.inner_text('#app'),tag+' Collectibles lists Other TCGs')
        perr=[e for e in errs if 'PAGEERR' in e];ok(not perr,tag+' no page errors '+str(perr[:2]))
        ctx.close()
    b.close()
print('FAILS',len(F))
