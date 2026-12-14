import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
SEED=open('/home/claude/cobrakind/tools/check/chat/flow_shots.py').read().split('SEED=r"""')[1].split('"""')[0]
SEED=SEED.replace("{from:'me',ts:now-4*m,text:'Would you take $180?',offer:180,kind:'offer'}","{from:'me',ts:now-49*60*m,text:'Would you take $180?',offer:180,kind:'offer'}")
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1300)
    for h in ['#messages-104','#messages-102']:
        go(pg,h,1200);print(h,pg.evaluate("document.querySelector('.thpane .flow').innerText.replace(/\\s+/g,' ').slice(0,170)"))
    pg.screenshot(path='/tmp/ks/exp.png')
