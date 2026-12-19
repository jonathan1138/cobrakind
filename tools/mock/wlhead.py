# Dec 19 mock: coloured watchlist group headers, normal and edit views. Writes /tmp/ks/wlh_<theme>.png
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
now=int(time.time()*1000)
watch=[{'ref':r,'c':1,'e':0,'at':now-k*1000,'t':''} for k,r in enumerate(['pm:1062','pm:829','g:snes:1674','g:nes:334'])]
INIT="try{localStorage.setItem('ck-watch',%s)}catch(e){}"%json.dumps(json.dumps(watch))
CSS=open('/home/claude/cobrakind/tools/mock/wlhead.css').read()
VARS="(()=>{document.querySelectorAll('#app section.wlg').forEach(s=>{const c=getComputedStyle(s);s.style.setProperty('--wlpt',c.paddingTop);s.style.setProperty('--wlpx',c.paddingLeft)})})()"
LAB={'':'Now','a':'A  Band (like Blotter)','b':'B  Marigold to cyan wash','c':'C  Band + wash'}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (True,False):
        ctx,pg,errs=page(b,True,light,INIT);gfonts.use(pg)
        pg.goto(BASE+'#home');pg.wait_for_timeout(1200);pg.evaluate("location.hash='#watchlist'");pg.wait_for_timeout(3000)
        pg.evaluate("css=>{const s=document.createElement('style');s.textContent=css;document.head.appendChild(s)}",CSS)
        rows=[]
        for mode in ('view','edit'):
            if mode=='edit':
                pg.evaluate("(()=>{const b=[...document.querySelectorAll('#app button')].find(x=>x.textContent.trim()==='Edit');if(b)b.click()})()");pg.wait_for_timeout(1500)
            pg.evaluate(VARS)
            top=pg.evaluate("Math.max(0,document.querySelector('#app section.wlg').getBoundingClientRect().top+scrollY-20)")
            pg.evaluate(f"scrollTo(0,{top})");pg.wait_for_timeout(400)
            shots=[]
            for v in ['','a','b','c']:
                pg.evaluate("v=>{const h=document.documentElement;if(v)h.dataset.mk=v;else delete h.dataset.mk}",v);pg.wait_for_timeout(250)
                p=f"/tmp/ks/wlh_{mode}_{v or 'now'}_{'L' if light else 'D'}.png";pg.screenshot(path=p,clip={'x':0,'y':0,'width':390,'height':420});shots.append((v,p))
            rows.append((mode,shots))
        W,H=780,840;LH=56
        out=Image.new('RGB',(W*4+60,(H+LH)*2+40),'#ffffff' if light else '#0E1524');d=ImageDraw.Draw(out)
        f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
        for r,(mode,shots) in enumerate(rows):
            for k,(v,p) in enumerate(shots):
                x=k*(W+20);y=r*(H+LH+40);d.text((x+12,y+12),LAB[v]+('' if mode=='view' else '  (edit)'),fill='#111' if light else '#eee',font=f);out.paste(Image.open(p),(x,y+LH))
        out=out.resize((out.width//2,out.height//2));out.save(f"/tmp/ks/wlh_{'L' if light else 'D'}.png")
        print('light' if light else 'dark',[e for e in errs if 'ERR_FAILED' not in e][:2]);ctx.close()
    b.close()
