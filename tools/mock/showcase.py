# Dec 17 mock: showcase basket — clear "to look at, not for sale"; phone, light and dark
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
CSS=open('/home/claude/cobrakind/tools/mock/showcase.css').read();JS=open('/home/claude/cobrakind/tools/mock/showcase.js').read()
V=[('Now','Today, for comparison',None),('1  Display band','"On display, not for sale" band; violet gallery tint','sA'),
   ('2  Gallery placard','Framed card; a museum-label placard under the title','sB'),('3  Corner ribbon','"Not for sale" ribbon over the corner; eye on the chip','sC')]
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30);small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
for light in [True,False]:
    shots=[]
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg)
        pg.goto(BASE+'#home');pg.wait_for_timeout(1500);go(pg,'#basket-s5',3000)
        pg.evaluate("css=>{const s=document.createElement('style');s.textContent=css;document.head.appendChild(s)}",CSS);pg.evaluate(JS)
        y=pg.evaluate("document.querySelector('body>#app .bxhero').getBoundingClientRect().top+scrollY-80")
        for i,(n,d,c) in enumerate(V):
            pg.evaluate("m=>window.__scMode(m)",c);pg.evaluate(f"scrollTo(0,{y})");pg.wait_for_timeout(500)
            p=f'/tmp/ks/sc_{light}_{i}.png';pg.screenshot(path=p,clip={'x':0,'y':60,'width':390,'height':600});shots.append((n,d,p))
        print([e for e in errs if 'ERR_FAILED' not in e]);ctx.close();b.close()
    W,H=780,1200;pad=24;top=90
    G=Image.new('RGB',(len(shots)*W+(len(shots)+1)*pad,H+top+2*pad),(214,217,224) if light else (40,44,54));dr=ImageDraw.Draw(G)
    for i,(n,d,p) in enumerate(shots):
        x=pad+i*(W+pad);yy=pad
        dr.text((x,yy),n,font=font,fill=(20,20,20) if light else (240,240,240));dr.text((x,yy+42),d,font=small,fill=(60,60,60) if light else (200,200,200))
        G.paste(Image.open(p).convert('RGB'),(x,yy+top))
    G.save(f'/tmp/ks/showcase_{"light" if light else "dark"}.png')
