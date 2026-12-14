# Screenshots: python3 shots.py <name> <hash> [phone] [light] [mode=generic|drawn|real] [scroll=y] [full]
import sys,json
sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
a=sys.argv[1:];name,h=a[0],a[1];phone='phone' in a;light='light' in a;full='full' in a
mode=next((x.split('=')[1] for x in a if x.startswith('mode=')),'drawn');sy=int(next((x.split('=')[1] for x in a if x.startswith('scroll=')),'0'))
init="try{localStorage.setItem('ck-imgp',JSON.stringify({mode:{arcade:'%s'},off:{},host:{}}))}catch(e){}"%mode
if mode=='real':init+="window.CK_IMG={base:'http://ck.test/testimg'};"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,phone,light,init)
    pg.goto(BASE);pg.wait_for_timeout(1200);go(pg,h,2200)
    if sy:pg.evaluate(f'scrollTo(0,{sy})');pg.wait_for_timeout(500)
    pg.screenshot(path=f'/tmp/shot_{name}.png',full_page=full)
    print(name,'errs',errs)
    b.close()
