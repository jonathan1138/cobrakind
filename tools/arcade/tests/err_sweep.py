# Error sweep: arcade routes plus the shared pages it touches, desktop and phone, dark and light. Prints ERR [...]
import sys
sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
R=['#home','#m-items','#m-live','#arcade','#arcade-all','#armakers','#armk-namco','#argenres','#areras','#arseries','#arc-pacman','#arc-pacman-reviews','#arc-galaga','#arc-mslug','#arc-starwars','#arc-pong',
   '#search','#watchlist','#pinball','#pm-2684','#pokemon','#games','#baskets','#admin-images','#admin-arcade','#m-aggregator','#messages','#me-posts']
modes=[(p,l) for p in (False,True) for l in (False,True)] if '--all' in sys.argv else [(False,False),(True,False)]
out=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone,light in modes:
        ctx,pg,errs=page(b,phone,light)
        pg.goto(BASE);pg.wait_for_timeout(1500)
        for h in R:
            n=len(errs);go(pg,h,1100)
            for e in errs[n:]:out.append(f"{'phone' if phone else 'desk'}{' light' if light else ''} {h}: {e}")
            if h.startswith('#arc-') and not pg.query_selector('.book'):out.append(f'{h}: no order book')
        ctx.close()
    b.close()
print('ERR',out)
print('MISSING (not on the live site either):',sorted(set(MISS)))
