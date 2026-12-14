import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;tg='l' if LT else 'k'
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,LT,"localStorage.setItem('ck-agg','[\"m:items\"]');localStorage.setItem('ck-mkp-recent',JSON.stringify(['m:items']))")
    pg.goto(BASE+'#home');pg.wait_for_timeout(1300);go(pg,'#m-aggregator',3000);go(pg,'#post-16vl4ci',2500)
    pg.screenshot(path=f'/tmp/ks/m_{tg}_0.png')
    pg.locator('.ppdock .btn').first.tap();pg.wait_for_timeout(900);pg.screenshot(path=f'/tmp/ks/m_{tg}_1.png')
    pg.locator('.kindsw [data-kind=trade]').tap();pg.wait_for_timeout(900);pg.screenshot(path=f'/tmp/ks/m_{tg}_2.png')
    pg.locator('#intm [data-close]').first.tap();pg.wait_for_timeout(500)
    pg.locator('#mkp').tap();pg.wait_for_timeout(900);pg.screenshot(path=f'/tmp/ks/m_{tg}_3.png')
    print(pg.evaluate("[...document.querySelectorAll('#mkpm h4, #mkpm a b')].slice(0,4).map(e=>e.tagName+' '+getComputedStyle(e).fontWeight+' '+getComputedStyle(e).fontSize)"))
    print([e for e in errs if 'ERR_FAILED' not in e][:4])
