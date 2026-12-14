import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
SEED=open('/home/claude/cobrakind/tools/check/chat/flow_shots.py').read().split('SEED=r"""')[1].split('"""')[0]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,SEED)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1300);go(pg,'#messages-105',1500)
    M="(()=>{const w=document.querySelector('.w.inroom').getBoundingClientRect(),t=document.getElementById('tabbar').getBoundingClientRect(),f=document.querySelector('.thpane .flow').getBoundingClientRect();return [Math.round(w.top),Math.round(w.bottom),Math.round(t.top),Math.round(f.bottom),scrollY,document.querySelector('.w.inroom').style.getPropertyValue('--roomh'),getComputedStyle(document.querySelector('#cmsg')).fontSize]})()"
    print('start',pg.evaluate(M))
    pg.locator('#cmsg').tap();pg.wait_for_timeout(300)
    pg.set_viewport_size({'width':390,'height':500});pg.wait_for_timeout(400);print('kbd',pg.evaluate(M))
    pg.evaluate("document.activeElement.blur()");pg.set_viewport_size({'width':390,'height':844});pg.wait_for_timeout(600);print('after',pg.evaluate(M))
    pg.screenshot(path='/tmp/ks/kb.png')
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
