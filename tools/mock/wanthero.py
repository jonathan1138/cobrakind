# Dec 17 mock: want listing hero card in want colours; phone, light and dark
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
CSS=open('/home/claude/cobrakind/tools/mock/wanthero.css').read()
V=[('Now','Today, for comparison',None),('1  Warm wash','Soft cream-to-sand card, faint marigold edge','w1'),('2  Marigold glow','Neutral card, a marigold glow from the top corner','w2'),
   ('3  Want pill','Same tint and marigold edge as the "I want this" button','w3'),('4  Top fade','Marigold at the top fading to neutral, thin marigold top line','w4')]
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30);small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
for light in [True,False]:
    shots=[]
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg)
        pg.goto(BASE+'#home');pg.wait_for_timeout(1500);go(pg,'#g-snes-1674',3000)
        pg.evaluate("(()=>{const a=document.querySelector('body>#app .dpob .hmc.a[data-dpk],body>#app .dpob .hmr:nth-child(2) .hmc.a');(a.closest('[data-dpk]')||a).click()})()");pg.wait_for_timeout(3000)
        print(pg.evaluate("location.hash"),pg.evaluate("!!document.querySelector('body>#app .ppg.want')"))
        pg.evaluate("css=>{const s=document.createElement('style');s.textContent=css;document.head.appendChild(s)}",CSS)
        y=pg.evaluate("document.querySelector('body>#app .pphero').getBoundingClientRect().top+scrollY-70");pg.evaluate(f"scrollTo(0,{y})");pg.wait_for_timeout(700)
        for i,(n,d,c) in enumerate(V):
            pg.evaluate("c=>{const a=document.querySelector('body>#app');if(c)a.dataset.mock=c;else delete a.dataset.mock}",c);pg.wait_for_timeout(300)
            p=f'/tmp/ks/wh_{light}_{i}.png';pg.screenshot(path=p,clip={'x':0,'y':40,'width':390,'height':420});shots.append((n,d,p))
        print([e for e in errs if 'ERR_FAILED' not in e]);ctx.close();b.close()
    W,H=780,840;pad=24;top=90
    G=Image.new('RGB',(len(shots)*W+(len(shots)+1)*pad,H+top+2*pad),(214,217,224) if light else (40,44,54));dr=ImageDraw.Draw(G)
    for i,(n,d,p) in enumerate(shots):
        x=pad+i*(W+pad);yy=pad
        dr.text((x,yy),n,font=font,fill=(20,20,20) if light else (240,240,240));dr.text((x,yy+42),d,font=small,fill=(60,60,60) if light else (200,200,200))
        G.paste(Image.open(p).convert('RGB'),(x,yy+top))
    G.save(f'/tmp/ks/wanthero_{"light" if light else "dark"}.png')
