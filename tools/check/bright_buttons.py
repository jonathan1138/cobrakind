import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
SEED=open('/home/claude/cobrakind/tools/check/chat/flow_shots.py').read().split('SEED=r"""')[1].split('"""')[0]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+";localStorage.setItem('ck-agg','[\"m:items\"]')")
    pg.goto(BASE+'#home');pg.wait_for_timeout(1300)
    for h in ['#home','#modern','#pinball','#search','#watchlist','#me-deals','#deal-9001','#me','#me-posts','#m-aggregator','#post-16vl4ci','#baskets','#welcome']:
        go(pg,h,2200)
        r=pg.evaluate("""[...document.querySelectorAll('button,a,[role=button]')].filter(e=>{if(!e.offsetParent)return false;const c=getComputedStyle(e);return /rgb\\((74, 222, 128|251, 113, 133)\\)/.test(c.borderTopColor+' '+c.color+' '+c.backgroundColor)}).slice(0,8).map(e=>String(e.className).slice(0,30)+':'+e.textContent.trim().slice(0,16))""")
        if r:print(h,r)
