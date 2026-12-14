"""Getting started wizard: a new member lands on #start, sets up the account, picks what they collect, fills All my stuff, finishes.
   python3 tools/check/onboarding/wizard.py [light] [desktop]   (screenshots to /tmp/ks/onb_*.png)"""
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;PH='desktop' not in sys.argv;tag=('l' if LT else 'k')+('p' if PH else 'd')
NEW="try{if(!sessionStorage.getItem('x')){sessionStorage.setItem('x',1);['ck-onb','ck-onb-step','ck-colls','ck-profile','ck-interests'].forEach(k=>localStorage.removeItem(k))}}catch(e){}"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,PH,LT,NEW)
    def tap(sel,wait=900):
        el=pg.locator(sel).first;el.scroll_into_view_if_needed();el.tap() if PH else el.click();pg.wait_for_timeout(wait)
    shot=lambda n:pg.screenshot(path='/tmp/ks/onb_%s_%s.png'%(tag,n))
    pg.goto(BASE+'#home');pg.wait_for_timeout(2500);print('landed',pg.evaluate('location.hash'),'| tabbar shown',pg.evaluate("getComputedStyle(document.querySelector('#tabbar')).display"))
    shot('0');pg.fill('#onbn','Sam Rivera');pg.fill('#onbh','@SamR');pg.fill('#onbz','5320');tap('[data-onbnext]',500);print('bad zip stays',pg.evaluate("!!document.querySelector('#onbz')"))
    pg.fill('#onbz','53202');tap('[data-onbnext]',1200);print('profile',pg.evaluate("JSON.parse(localStorage.getItem('ck-profile')).handle"))
    tap('[data-onbk="watches"]',200);tap('[data-onbk="pokemon-tcg"]',200);shot('1')
    print('tabs',pg.evaluate("[...document.querySelectorAll('[data-onbt]')].map(a=>a.innerText.replace(/\\s+/g,' ')).join(' | ')"),'|',pg.evaluate("document.querySelector('#onbcnt').innerText"))
    tap('[data-onbt=vehicles]',900);print('vehicles groups',pg.evaluate("[...document.querySelectorAll('.onbg h3')].map(h=>h.innerText.replace(/\\s+/g,' ')).join(' | ')"));tap('[data-onbk="classic-and-collector-cars"]',300);shot('1v')
    tap('[data-onbt=items]',900);print('collectibles groups',pg.evaluate("document.querySelectorAll('.onbg').length"),pg.evaluate("document.querySelectorAll('.onbpanel .onbchip').length"));shot('1c')
    print('count',pg.evaluate("document.querySelector('#onbcnt').innerText"),'tab badge',pg.evaluate("document.querySelector('[data-onbtc=vehicles]').innerText"))
    print('interests',pg.evaluate("localStorage.getItem('ck-interests')"));tap('[data-onbnext]',1500);shot('2');print('step2 says',pg.evaluate("document.querySelector('.onbgl').innerText.replace(/\\s+/g,' ')"))
    for k,r in enumerate([5,8]):
        tap('[data-onbadd]',1500)
        if pg.locator('#intm [data-more]').count():tap('#intm [data-more]',1200)
        if not pg.locator('#intm [data-mk="p:snes"]').count():pg.fill('#mkq','snes');pg.wait_for_timeout(600)
        tap('#intm [data-mk="p:snes"]',1500);pg.locator('#intm [data-ref]').nth(r).click();pg.wait_for_timeout(1000)
        tap('#intm [data-cd="1"]',200);tap('#asgo',1300);tap('#ssave',1800)
    print('after adds',pg.evaluate('location.hash'),pg.evaluate("document.querySelector('.onbgl').innerText.replace(/\\s+/g,' ')"),pg.evaluate("document.querySelectorAll('.onbit').length"));shot('2b')
    tap('[data-onbnext]',1200);shot('3');print('done says',pg.evaluate("document.querySelector('.onb h1').innerText"))
    tap('[data-onbgo]',2000);print('finished',pg.evaluate('location.hash'),pg.evaluate("localStorage.getItem('ck-onb')"),'| tabbar',pg.evaluate("getComputedStyle(document.querySelector('#tabbar')).display"))
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500);print('home again',pg.evaluate('location.hash'))
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
