# Dec 19 mock: desktop board card fonts. Writes /tmp/ks/bf_<theme>.png (now / a / b / c)
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
CSS=open('/home/claude/cobrakind/tools/mock/boardfont.css').read()
LAB={'':'Now','a':'A  +1 all round','b':'B  +2 all round, bigger avatar','c':'C  Name and price lead, note quiet'}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (True,False):
        ctx,pg,errs=page(b,False,light,'');gfonts.use(pg);pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(1000);go(pg,'#g-snes-431',3500)
        pg.evaluate("css=>{const s=document.createElement('style');s.textContent=css;document.head.appendChild(s)}",CSS)
        y=pg.evaluate("(()=>{const B=[...document.querySelectorAll('.hmbook')].find(b=>b.getBoundingClientRect().height>0);return B.getBoundingClientRect().top+scrollY-10})()")
        pg.evaluate(f"scrollTo(0,{y})");pg.wait_for_timeout(500)
        shots=[]
        for v in ['','a','b','c']:
            pg.evaluate("v=>{const h=document.documentElement;if(v)h.dataset.mk=v;else delete h.dataset.mk}",v);pg.wait_for_timeout(300)
            p=f"/tmp/ks/bf_{v or 'now'}_{'L' if light else 'D'}.png";pg.screenshot(path=p,clip={'x':40,'y':40,'width':1200,'height':520});shots.append((v,p))
        ims=[Image.open(p) for _,p in shots];W,H=ims[0].size;LH=50
        out=Image.new('RGB',(W*2+20,(H+LH)*2+20),'#ffffff' if light else '#0E1524');d=ImageDraw.Draw(out)
        f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
        for k,((v,_),im) in enumerate(zip(shots,ims)):
            x=(k%2)*(W+20);yy=(k//2)*(H+LH+20);d.text((x+10,yy+12),LAB[v],fill='#111' if light else '#eee',font=f);out.paste(im,(x,yy+LH))
        out.save(f"/tmp/ks/bf_{'L' if light else 'D'}.png")
        print('light' if light else 'dark',[e for e in errs if 'ERR_FAILED' not in e][:2]);ctx.close()
    b.close()
