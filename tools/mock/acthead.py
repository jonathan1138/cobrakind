# Dec 17 mock: market Activity header (tabs + time range), phone; light and dark
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
CSS=open('/home/claude/cobrakind/tools/mock/acthead.css').read()
V=[('Now','Today, for comparison',None),('1  Underline tabs','Text tabs with a bar under the open one; range in one track','v1'),
   ('2  One framed bar','Tabs in a single bar with a crisp edge; range as plain text','v2'),('3  Squared, bold edges','Square chips with firm borders; open one filled','v3'),
   ('4  Headline tabs','Open tab reads as a heading; small range switch at right','v4')]
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30);small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
for light in [True,False]:
    shots=[]
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg)
        pg.goto(BASE+'#home');pg.wait_for_timeout(1500);go(pg,'#arcade',3000)
        pg.evaluate("css=>{const s=document.createElement('style');s.textContent=css;document.head.appendChild(s)}",CSS)
        for i,(n,d,c) in enumerate(V):
            pg.evaluate("c=>{const a=document.querySelector('body>#app');if(c)a.dataset.mock=c;else delete a.dataset.mock}",c);pg.wait_for_timeout(300)
            pg.evaluate("scrollTo(0,0);document.querySelectorAll('body>#app *').forEach(e=>{if(e.scrollTop)e.scrollTop=0})");pg.wait_for_timeout(900);pg.wait_for_timeout(500)
            p=f'/tmp/ks/ah_{light}_{i}.png';pg.screenshot(path=p,clip={'x':0,'y':280,'width':390,'height':560});shots.append((n,d,p))
        print([e for e in errs if 'ERR_FAILED' not in e]);ctx.close();b.close()
    W,H=780,1120;pad=24;top=90
    G=Image.new('RGB',(5*W+6*pad,H+top+2*pad),(214,217,224) if light else (40,44,54));dr=ImageDraw.Draw(G)
    for i,(n,d,p) in enumerate(shots):
        x=pad+i*(W+pad);y=pad
        dr.text((x,y),n,font=font,fill=(20,20,20) if light else (240,240,240));dr.text((x,y+42),d,font=small,fill=(60,60,60) if light else (200,200,200))
        G.paste(Image.open(p).convert('RGB'),(x,y+top))
    G.save(f'/tmp/ks/acthead_{"light" if light else "dark"}.png')
