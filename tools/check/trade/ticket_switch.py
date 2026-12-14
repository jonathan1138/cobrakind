import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;tg='l' if LT else 'k'
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,LT,"localStorage.setItem('ck-agg','[\"m:items\"]')")
    pg.goto(BASE+'#home');pg.wait_for_timeout(1300);go(pg,'#m-aggregator',3000);go(pg,'#post-16vl4ci',2500)
    pg.locator('.ppdock .btn').first.tap();pg.wait_for_timeout(900);pg.screenshot(path=f'/tmp/ks/{tg}_p.png')
    pg.locator('.kindsw [data-kind=trade]').tap()
    H=[]
    for k in range(10):
        H.append(pg.evaluate("(()=>{const s=document.querySelector('#intm .sheet');const w=document.querySelector('#intm .kindsw');return [Math.round(s.getBoundingClientRect().height),s.className.includes('trsheet'),w&&w.dataset.on]})()"));pg.wait_for_timeout(35)
    print(H);pg.wait_for_timeout(500);pg.screenshot(path=f'/tmp/ks/{tg}_t.png')
    pg.locator('.kindsw [data-kind=price]').tap();pg.wait_for_timeout(600)
    pi=pg.locator('#ctp');pi.fill('');pi.type('1000');pg.wait_for_timeout(200)
    print(pg.evaluate("[document.querySelector('#ctpn').textContent,document.querySelector('[data-send]').textContent]"))
    print([e for e in errs if 'ERR_FAILED' not in e][:4])
