import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
SEED=open('/home/claude/cobrakind/tools/check/chat/flow_shots.py').read().split('SEED=r"""')[1].split('"""')[0]
SEED=SEED.replace("price:150,step:1,","price:150,step:4,stars:4,")
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1300);go(pg,'#messages-105',1500);pg.screenshot(path='/tmp/ks/done1.png')
    go(pg,'#deal-9001',1500);pg.screenshot(path='/tmp/ks/done2.png');pg.locator('[data-dhide]').tap();pg.wait_for_timeout(400);go(pg,'#messages',800);go(pg,'#deal-9001',1200);print('card after x',pg.locator('.dact1').count());pg.screenshot(path='/tmp/ks/done3.png')
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
