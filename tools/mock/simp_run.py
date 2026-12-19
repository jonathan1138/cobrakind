# Dec 19 simplify audit helper: open a page (from tools/audit/buttons.py PAGES, phone, light) and run JS given on stdin; prints result
import sys,os;exec(open('tools/audit/buttons.py').read().split('out={}')[0])
name=os.environ['P'];JS=sys.stdin.read()
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    route,act=[(r,a) for n,r,a in PAGES if n==name][0]
    ctx,pg,errs=page(b,os.environ.get('D')!='desk',True,INIT);gfonts.use(pg)
    pg.goto(BASE+'#home');pg.wait_for_timeout(900)
    if route!='#home':go(pg,route,3000)
    if act:pg.evaluate(act);pg.wait_for_timeout(3200)
    print(pg.evaluate(JS));ctx.close();b.close()
