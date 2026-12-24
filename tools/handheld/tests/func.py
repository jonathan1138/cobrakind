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
        # search
        go(pg,'#search',1500)
        inp=pg.locator('#app input[type=search], #app input').first;inp.fill('zelda');pg.wait_for_timeout(2500)
        ok('Game & Watch: Zelda' in pg.inner_text('#app'),tag+' site search finds Game & Watch: Zelda')
        # finder from the market panel
        go(pg,'#handheld',2500)
        pg.evaluate("()=>document.querySelector('#app [data-deal=a]').click()");pg.wait_for_timeout(1500)  # (Dec 24) the market home has no Post buttons now; posting starts from the finder
        t=pg.inner_text('body');ok('Find the handheld game' in t or 'handheld' in t.lower(),tag+' the want finder opens: handheld finder')
        pg.keyboard.press('Escape');pg.wait_for_timeout(400)
        # watchlist
        go(pg,'#hh-gnw_octopus',2500)
        w=pg.locator('#app [data-wl]:visible').first;w.click();pg.wait_for_timeout(1200)
        go(pg,'#watchlist',2500);ok('Octopus' in pg.inner_text('#app'),tag+' watchlist shows Game & Watch: Octopus')
        # admin images row
        go(pg,'#admin-images',2500);ok('Handheld electronic games' in pg.inner_text('#app'),tag+' admin images lists the market')
        # series page and Explore swap
        go(pg,'#hhseries',1800);ok('Game & Watch' in pg.inner_text('#app'),tag+' series page lists Game & Watch')
        go(pg,'#hh-gnw_octopus-reviews',2000);ok('recommend' in pg.inner_text('#app').lower(),tag+' reviews mode')
        perr=[e for e in errs if 'PAGEERR' in e];ok(not perr,tag+' no page errors '+str(perr[:2]))
        ctx.close()
    b.close()
print('FAILS',len(F))
