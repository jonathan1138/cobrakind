import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
SEED=open(__file__.replace('flow_actions','flow_shots')).read().split('SEED=r"""')[1].split('"""')[0]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+";localStorage.setItem('ck-flopen','1')")
    pg.goto(BASE+'#home');pg.wait_for_timeout(1400)
    F=lambda:pg.evaluate("(()=>{const f=document.querySelector('.thpane .flow');return f?f.className+' | '+f.innerText.replace(/\\s+/g,' ').slice(0,90):'none'})()")
    tap=lambda sel,w=900:(pg.locator(sel).first.tap(),pg.wait_for_timeout(w))
    go(pg,'#messages-101',1200);print('texts only',pg.evaluate("[...document.querySelectorAll('#msgs>*')].map(e=>e.className.split(' ')[0]).join(',')"))
    tap('[data-flhist]',600);print('history',pg.evaluate("[...document.querySelectorAll('.flh li')].map(l=>l.innerText.replace(/\\s+/g,' '))"));pg.screenshot(path='/tmp/flow/hist.png');tap('#dsheet .dsok',400)
    go(pg,'#messages-105',1200);tap('.flow [data-fds]',900);print('105 meet ->',F());tap('.flow [data-fds]',900);print('105 pay ->',F())
    go(pg,'#messages-101',1200);tap('[data-flhow]',500);print('sheet',pg.evaluate("document.querySelector('#dsheet h2').textContent+' / '+document.querySelector('.flsteps li.now').innerText"));pg.screenshot(path='/tmp/flow/sheet.png');tap('.dsok',300)
    tap('.flow [data-acc]',1500);print('after accept',pg.evaluate('location.hash'))
    go(pg,'#messages-101',1200);print(' 101 now',F(),pg.evaluate("document.querySelectorAll('[data-dealbtn]').length"))
    go(pg,'#messages-102',1200);tap('.flow [data-cdeal]',1500);print('102 confirm ->',pg.evaluate('location.hash'),F())
    go(pg,'#messages-104',1200);tap('.flow [data-wd]',1200);print('104 withdraw ->',F())
    go(pg,'#messages-103',1200);tap('.flow [data-mo]',1200);print('103 offer sheet',pg.evaluate("!!document.querySelector('#intm:not([hidden]) , .sheet')"))
    pg.goto(BASE+'#home');pg.wait_for_timeout(800);go(pg,'#messages-106',1200);tap('.flow [data-trx]',800);pg.screenshot(path='/tmp/flow/ask.png')
    ok=pg.locator('button:has-text("Decline")').last;ok.tap();pg.wait_for_timeout(1200);print('106 decline ->',pg.evaluate('location.hash'),F())
    print([e for e in errs if 'ERR_FAILED' not in e][:5])
