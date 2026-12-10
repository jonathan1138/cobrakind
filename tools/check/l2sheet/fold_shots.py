import sys;sys.path.insert(0,'.')
from harness import *
from playwright.sync_api import sync_playwright
light='light' in sys.argv;h=sys.argv[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,light,"try{localStorage.setItem('ck-lfjs','1')}catch(e){}" if 'js' in sys.argv else '')
    pg.goto(BASE);pg.wait_for_timeout(1200);go(pg,h,2500)
    cdp=ctx.new_cdp_session(pg);cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':380,'y':30}]})
    S=pg.evaluate("(()=>{const bk=document.querySelector('.book.gbk');return Math.round(bk.getBoundingClientRect().top+scrollY-65)})()");print('S',S)
    for k,fr in enumerate([.25,.5,.75,.92]):
        pg.evaluate(f"window.scrollTo({{top:{int(S*fr)},behavior:'instant'}})");pg.wait_for_timeout(250)
        pg.screenshot(path=f'/tmp/fs{k}.png');print(fr,pg.evaluate('scrollY'),pg.evaluate("document.querySelector('.ghead>*').style.transform"))
    b.close()
from PIL import Image
ims=[Image.open(f'/tmp/fs{n}.png').resize((390,844)) for n in range(4)]
W=Image.new('RGB',(1560,844));[W.paste(im,(i*390,0)) for i,im in enumerate(ims)];W.save('/tmp/fold4.png')
