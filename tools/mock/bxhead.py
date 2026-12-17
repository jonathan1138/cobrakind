# Dec 16 mock: banner headers for a browsed basket (Rob M.'s "NES classics"), phone; light and dark
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
CSS=open('/home/claude/cobrakind/tools/mock/bxhead.css').read()
JS=open('/home/claude/cobrakind/tools/mock/bxhead.js').read()
V=[('1  Cover banner','Her items as a banner; owner badge sits on its edge','v1'),
   ('2  One hero card','Header, price and buttons in one tinted card; a fanned stack','v2'),
   ('3  Owner-colour band','A band in the seller\'s colour; price card floats on its edge','v3'),
   ('4  Shelf strip','Seller bar on top, a shelf of the items, then the title','v4')]
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',21)
for light in [True,False]:
    shots=[]
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg)
        pg.goto(BASE+'#home');pg.wait_for_timeout(1200);go(pg,'#basket-l4',3500)
        pg.evaluate("css=>{const s=document.createElement('style');s.textContent=css;document.head.appendChild(s)}",CSS)
        pg.evaluate(JS)
        for i,(n,d,cls) in enumerate(V):
            pg.evaluate("c=>{document.querySelector('body>#app').dataset.mock=c;scrollTo(0,0)}",cls);pg.wait_for_timeout(500)
            p=f'/tmp/ks/bxh_{light}_{i}.png';pg.screenshot(path=p,clip={'x':0,'y':0,'width':390,'height':700});shots.append((n,d,p))
        print([e for e in errs if 'ERR_FAILED' not in e]);ctx.close();b.close()
    W,H=780,1400;pad=24;top=96
    G=Image.new('RGB',(4*W+5*pad,H+top+2*pad),(214,217,224) if light else (40,44,54));dr=ImageDraw.Draw(G)
    for i,(n,d,p) in enumerate(shots):
        x=pad+i*(W+pad);y=pad
        dr.text((x,y),n,font=font,fill=(20,20,20) if light else (240,240,240));dr.text((x,y+42),d,font=small,fill=(60,60,60) if light else (200,200,200))
        G.paste(Image.open(p).convert('RGB'),(x,y+top))
    G.save(f'/tmp/ks/bxhead_{"light" if light else "dark"}.png')
