import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
SEED=open('/home/claude/cobrakind/tools/check/chat/flow_shots.py').read().split('SEED=r"""')[1].split('"""')[0]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1300)
    F=lambda:pg.evaluate("(()=>{const f=document.querySelector('.thpane .flow');return f?f.innerText.replace(/\\s+/g,' ').slice(0,190):'none'})()")
    # 101: Dana countered $27, then I texted "How about 21" -> mismatch
    go(pg,'#messages-101',1200);print('101 mismatch:',F());pg.screenshot(path='/tmp/ks/cap1.png')
    pg.locator('.flow [data-mism]').tap();pg.wait_for_timeout(2400);print('after make official:',F())
    # keep countering via the mism path to hit the cap: type a low price and make it official, three times
    for k in range(4):
        pg.locator('#cmsg').fill('Could you do $18');pg.locator('#cmsg').press('Enter') if False else None
        pg.evaluate("(()=>{const t=document.querySelector('#cmsg');t.value='Could you do $18';t.form.requestSubmit?t.form.requestSubmit():t.form.submit()})()");pg.wait_for_timeout(2600)
        print(' round',k,F())
        if pg.locator('.flow [data-mism]').count():pg.locator('.flow [data-mism]').tap();pg.wait_for_timeout(2400);print('  sent ->',F())
        else:break
    pg.screenshot(path='/tmp/ks/cap2.png')
    # 105: deal at $150, text a different price
    go(pg,'#messages-105',1200)
    pg.evaluate("(()=>{const t=document.querySelector('#cmsg');t.value='Could we do $140 instead?';t.form.requestSubmit()})()");pg.wait_for_timeout(2600);print('105 mismatch:',F())
    pg.locator('.flow [data-chg]').tap();pg.wait_for_timeout(2400);print('105 their yes:',F())
    pg.locator('.flow [data-chgok]').tap();pg.wait_for_timeout(800);print('105 after confirm:',F());pg.screenshot(path='/tmp/ks/cap3.png')
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
