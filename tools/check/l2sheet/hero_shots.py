import sys;sys.path.insert(0,'.')
from harness import *
from playwright.sync_api import sync_playwright
P=sys.argv[1].split(',')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for li in (False,True):
        ctx,pg,errs=page(b,True,li,'');pg.goto(BASE);pg.wait_for_timeout(1200)
        for h in P:
            go(pg,h,2500);pg.evaluate("scrollTo(0,0)");pg.wait_for_timeout(300);pg.screenshot(path=f'/tmp/h{int(li)}_{h}.png')
        print(errs);ctx.close()
    b.close()
from PIL import Image
for li in (0,1):
    I=[Image.open(f'/tmp/h{li}_{h}.png').resize((390,844)).crop((0,0,390,560)) for h in P]
    W=Image.new('RGB',(390*len(I),560));[W.paste(im,(i*390,0)) for i,im in enumerate(I)];W.save(f'/tmp/h{li}.png')
