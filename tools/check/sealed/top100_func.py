import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,False,False,'');pg.set_viewport_size({'width':1280,'height':900})
    pg.goto(BASE+'#games');pg.wait_for_timeout(3500)
    pg.evaluate("[...document.querySelectorAll('#band .mptabs .pill')].find(b=>b.textContent.trim()==='Top 100').click()");pg.wait_for_timeout(2000)
    pg.select_option('#band [data-mpf]',index=3);pg.wait_for_timeout(1500)
    r=pg.evaluate("[document.querySelectorAll('#band .mkpc').length,document.querySelectorAll('#band .mkr').length,(document.querySelector('#band .mptt')||{}).textContent]");print('filtered',r);F+=r[0]!=3
    h=pg.evaluate("document.querySelector('#band .mkpc').getAttribute('href')");pg.evaluate("document.querySelector('#band .mkpc').click()");pg.wait_for_timeout(3000)
    r=pg.evaluate("location.hash");print('opened',h,r);F+=not r.startswith(h)
    E=[e for e in errs if 'ERR_FAILED' not in e];print(E);F+=len(E)
    ctx.close();b.close()
print('FAILS',F)
