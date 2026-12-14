"""Market hero sweep (JD, Dec 13 night): every market with a picture, at phone to wide desktop widths, dark or light.
   Checks: title, intro and Join in the left half, Join's right edge on the half's right edge, picture in the right half and
   at least 70px tall, nothing past the screen edge, title not clipped. Contact sheets in /tmp/ks/hero_<theme>_<n>.png.
   python3 tools/check/hero_sweep.py [light]"""
import sys,os;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
LT='light' in sys.argv
MK=['games','modern','pinball','arcade','phones','funko','fx-minis','fx-plush','pokemon','mtg','cars']
W=[340,375,393,430,560,700,768,900,1024,1280,1440]
M="""()=>{const h=document.querySelector('.w.hero.mhx');if(!h)return {err:'no mhx'};const R=e=>e?e.getBoundingClientRect():null;
 const L=R(h.querySelector('.mhl')),A=R(h.querySelector('.mhr>*')),AR=R(h.querySelector('.mhr')),T=h.querySelector('.mhl>h1'),J=R(h.querySelector('.mjoin')),D=R(h.querySelector('.mhl>.lede'));
 const bad=[];if(!J)bad.push('no join');else{if(Math.abs(J.right-L.right)>1.5)bad.push('join not at right '+Math.round(J.right-L.right));if(J.bottom>L.bottom+1)bad.push('join below half')}
 if(A.height<70)bad.push('art small '+Math.round(A.height));if(A.left<L.right-1)bad.push('overlap');if(AR.right>innerWidth+1||L.left<0)bad.push('offscreen');
 if(T.scrollWidth>T.clientWidth+1)bad.push('title clipped');if(D&&D.right>L.right+1)bad.push('lede past half');
 const top=Math.min(L.top,AR.top),bot=Math.max(L.bottom,AR.bottom);
 return {bad,box:[Math.round(R(h).top+scrollY),Math.round(bot-top)],L:[Math.round(L.top),Math.round(L.height)],A:[Math.round(A.top),Math.round(A.height)]}}"""
rows=[];fails=[]
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
  for phone in (True,False):
    ctx,pg,errs=page(b,phone,LT)
    for w in [x for x in W if (x<761)==phone]:
      pg.set_viewport_size({'width':w,'height':900})
      for m in MK:
        pg.goto(BASE+'#home');pg.wait_for_timeout(300);pg.goto(BASE+'#'+m);pg.wait_for_timeout(1700)
        r=pg.evaluate(M)
        if r.get('err') or r['bad']:fails.append((m,w,r.get('err') or r['bad']))
        hero=pg.query_selector('.w.hero');bb=hero.bounding_box() if hero else None
        f='/tmp/ks/hx_%s_%d.png'%(m,w)
        if bb:pg.screenshot(path=f,clip={'x':0,'y':max(0,bb['y']-4),'width':w,'height':min(560,bb['height']+8)})
        rows.append((m,w,f))
    print('errs',[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
  b.close()
print('FAILS',len(fails));[print(' ',x) for x in fails[:60]]
# contact sheets: one per market, every width stacked
th='l' if LT else 'd'
for m in MK:
  ims=[(w,Image.open(f)) for (mm,w,f) in rows if mm==m and os.path.exists(f)]
  if not ims:continue
  sc=.5;Wd=int(max(i.width for _,i in ims)*sc);H=sum(int(i.height*sc)+22 for _,i in ims)
  S=Image.new('RGB',(Wd,H),(40,40,40));y=0;d=ImageDraw.Draw(S)
  for w,i in ims:
    d.text((4,y+4),f'{m} {w}px',fill=(255,200,80));y+=20;S.paste(i.resize((int(i.width*sc),int(i.height*sc))),(0,y));y+=int(i.height*sc)+2
  S.save(f'/tmp/ks/hero_{th}_{m}.png')
print('sheets done')
