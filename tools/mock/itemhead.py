# Dec 18 mock: tighter item-page header on phones (board card rests higher); light and dark
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
CSS=open('/home/claude/cobrakind/tools/mock/itemhead.css').read()
V=[('Now','Today',None),('1  Compact','Smaller picture, 2-line blurb','v1'),('2  Slim','Thumb, icons under title, no blurb','v2'),('3  Minimal','Slim, plus the breadcrumb row folds in','v3')]
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30);small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
for light in [False,True]:
    shots=[]
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg)
        pg.goto(BASE+'#home');pg.wait_for_timeout(1500);go(pg,'#arcade',3000)
        pg.evaluate("document.querySelector('#band [data-mpt=top]').click()");pg.wait_for_timeout(1800)
        pg.evaluate("document.querySelectorAll('.mptr .hti')[3].click()");pg.wait_for_timeout(3000)
        pg.evaluate("document.querySelector('.ghead .msm').click()");pg.wait_for_timeout(2000)
        pg.evaluate("css=>{const s=document.createElement('style');s.textContent=css;document.head.appendChild(s)}",CSS)
        for i,(n,d,c) in enumerate(V):
            pg.evaluate("c=>{const a=document.querySelector('#app');if(c)a.dataset.mock=c;else delete a.dataset.mock;dispatchEvent(new Event('resize'))}",c);pg.wait_for_timeout(500)
            pg.evaluate("scrollTo(0,0)");pg.wait_for_timeout(1400)
            top=pg.evaluate("Math.round(document.querySelector('.book').getBoundingClientRect().top)")
            p=f'/tmp/ks/ih_{light}_{i}.png';pg.screenshot(path=p);shots.append((n,d+f'  ·  card at {top}px',p))
            print(n,'book top',top)
        print([e for e in errs if 'ERR_FAILED' not in e]);ctx.close();b.close()
    W,H=780,1688;pad=24;top=90
    G=Image.new('RGB',(len(shots)*W+(len(shots)+1)*pad,H+top+2*pad),(214,217,224) if light else (40,44,54));dr=ImageDraw.Draw(G)
    for i,(n,d,p) in enumerate(shots):
        x=pad+i*(W+pad);y=pad
        dr.text((x,y),n,font=font,fill=(20,20,20) if light else (240,240,240));dr.text((x,y+42),d,font=small,fill=(60,60,60) if light else (200,200,200))
        G.paste(Image.open(p).convert('RGB'),(x,y+top))
    G.save(f'/tmp/ks/itemhead_{"light" if light else "dark"}.png')
