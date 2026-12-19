# Dec 18 mock: phone header wordmark font. Writes /tmp/ks/wm_<w>_<theme>.png (header strips for now/a/b/c stacked)
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
CSS=open('/home/claude/cobrakind/tools/mock/wordmark.css').read()
LAB={'':'Now: Inter 500, 17px','a':'A: smaller, Inter 600 15px','b':'B: brand font, Space Grotesk Bold 17px','c':'C: brand font, smaller, Space Grotesk Bold 15.5px','d':'D: B plus smaller picker text, 13px'}
fnt=ImageFont.truetype('/tmp/fonts/node_modules/@fontsource/inter/files/inter-latin-600-normal.woff',26) if False else None
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w in (390,720):
        for light in (True,False):
            ctx,pg,errs=page(b,True,light,'');gfonts.use(pg);pg.set_viewport_size({'width':w,'height':844})
            pg.goto(BASE+'#home');pg.wait_for_timeout(3500)
            pg.evaluate("css=>{const s=document.createElement('style');s.textContent=css;document.head.appendChild(s)}",CSS)
            shots=[]
            for v in ['','a','b','c','d']:
                pg.evaluate("v=>{const h=document.documentElement;if(v)h.dataset.mk=v;else delete h.dataset.mk;dispatchEvent(new Event('resize'))}",v);pg.wait_for_timeout(500)
                p=f'/tmp/ks/wm_{w}_{v or "now"}_{"L" if light else "D"}.png';pg.screenshot(path=p,clip={'x':0,'y':0,'width':w,'height':130});shots.append((v,p))
            print(w,light,pg.evaluate("getComputedStyle(document.querySelector('header .hd>.logo b')).fontFamily"),[e for e in errs if 'ERR_FAILED' not in e][:2])
            ims=[Image.open(p) for _,p in shots];W=ims[0].width;LH=56
            out=Image.new('RGB',(W,sum(i.height+LH for i in ims)),'#ffffff' if light else '#0E1524');d=ImageDraw.Draw(out);y=0
            try: f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
            except: f=None
            for (v,_),im in zip(shots,ims):
                d.text((20,y+14),LAB[v],fill='#111' if light else '#eee',font=f);y+=LH;out.paste(im,(0,y));y+=im.height
            out.save(f'/tmp/ks/wm_{w}_{"L" if light else "D"}.png');ctx.close()
    b.close()
