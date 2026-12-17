# Dec 16 mock: listing (post page) in the basket hero-card style, phone; light and dark
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
CSS=open('/home/claude/cobrakind/tools/mock/lsthead.css').read();JS=open('/home/claude/cobrakind/tools/mock/lsthead.js').read()
V=[('Now','Today\'s listing, for comparison',None),('1  Photo, then hero card','Seller, title, price and actions in one tinted card under the photo','v1'),
   ('2  Photo inside the hero','One card: photo on top, then seller, title, price, actions','v2'),('3  Hero with fanned photos','Like the basket: a fan of the photos beside the title; full photos below','v3')]
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30);small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',21)
for light in [True,False]:
    shots=[]
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg)
        pg.goto(BASE+'#home');pg.wait_for_timeout(1500);go(pg,'#g-snes-1674',3000)
        pg.evaluate("document.querySelectorAll('body>#app .dpb [data-dpk]')[1].click()");pg.wait_for_timeout(2500)
        pg.evaluate("css=>{const s=document.createElement('style');s.textContent=css;document.head.appendChild(s)}",CSS);pg.evaluate(JS)
        for i,(n,d,cls) in enumerate(V):
            pg.evaluate("c=>{const a=document.querySelector('body>#app');if(c){a.dataset.mock=c;a.querySelector('.mk-'+c+' .mkslot').appendChild(__car)}else{delete a.dataset.mock;__carHome[0].insertBefore(__car,__carHome[1])}scrollTo(0,0)}",cls);pg.wait_for_timeout(500)
            p=f'/tmp/ks/lh_{light}_{i}.png';pg.screenshot(path=p,clip={'x':0,'y':0,'width':390,'height':760});shots.append((n,d,p))
        print([e for e in errs if 'ERR_FAILED' not in e]);ctx.close();b.close()
    W,H=780,1520;pad=24;top=96
    G=Image.new('RGB',(4*W+5*pad,H+top+2*pad),(214,217,224) if light else (40,44,54));dr=ImageDraw.Draw(G)
    for i,(n,d,p) in enumerate(shots):
        x=pad+i*(W+pad);y=pad
        dr.text((x,y),n,font=font,fill=(20,20,20) if light else (240,240,240));dr.text((x,y+42),d,font=small,fill=(60,60,60) if light else (200,200,200))
        G.paste(Image.open(p).convert('RGB'),(x,y+top))
    G.save(f'/tmp/ks/lsthead_{"light" if light else "dark"}.png')
