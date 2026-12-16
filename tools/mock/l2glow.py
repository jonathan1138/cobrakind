# Dec 16 mock: other ways to give the light-mode Level 2 card its pop. Each variant is CSS injected into the live page (light mode, phone).
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
L='html[data-theme=light] body'
CARD=f'{L} :is(.hmbook,#zzv#zzv#zzv)'
BEF=f'{L} :is(.hmbook,#zzv#zzv#zzv)::before'
SH=f'{L} #app .w:has(>.book.gbk)>.book.gbk.dpon>.dpb.dpb'
EDGE='linear-gradient(140deg,color-mix(in srgb,#B36900 42%,transparent),rgba(255,255,255,.08) 40%,rgba(255,255,255,.06) 60%,color-mix(in srgb,#1BA4C5 50%,transparent))'
NEUTRAL='linear-gradient(rgba(255,255,255,.16),rgba(255,255,255,.16))'
BARS=f'{L} .dpb.dpb .hmc.a::before{{background:linear-gradient(to left,color-mix(in srgb,var(--dpa) 19%,transparent),color-mix(in srgb,var(--dpa) 3%,transparent))!important}}{L} .dpb.dpb .hmc.b::before{{background:linear-gradient(to right,color-mix(in srgb,var(--dpb) 17%,transparent),color-mix(in srgb,var(--dpb) 3%,transparent))!important}}'
V=[
 ('1  Now','Corner glows (as today)','' ),
 ('2  Top light','Warm-to-cool wash across the header, fading down',
  f'{BEF}{{display:block!important;inset:0 0 auto 0!important;height:190px;border-radius:22px 22px 0 0;background:linear-gradient(90deg,color-mix(in srgb,#B36900 16%,transparent),transparent 42%,transparent 58%,color-mix(in srgb,#1BA4C5 16%,transparent))!important;-webkit-mask-image:linear-gradient(#000,transparent);mask-image:linear-gradient(#000,transparent)}}'),
 ('3  Halo','Soft coloured light around the card, none inside',
  f'{BEF}{{display:none!important}}{SH}{{box-shadow:-10px -8px 34px -14px color-mix(in srgb,#B36900 60%,transparent),10px 14px 34px -14px color-mix(in srgb,#1BA4C5 60%,transparent)!important}}'),
 ('4  Light strip','Thin marigold-to-cyan bar along the top edge',
  f'{BEF}{{display:block!important;inset:0 0 auto 0!important;height:60px;border-radius:22px 22px 0 0;background:linear-gradient(90deg,#7E4100,#007390) top/100% 4px no-repeat,linear-gradient(90deg,color-mix(in srgb,#B36900 12%,transparent),color-mix(in srgb,#1BA4C5 12%,transparent)) top/100% 60px no-repeat!important;-webkit-mask-image:linear-gradient(#000 4px,rgba(0,0,0,.9) 5px,transparent);mask-image:linear-gradient(#000 4px,rgba(0,0,0,.9) 5px,transparent)}}{CARD}{{background:linear-gradient(#000,#000) padding-box,{NEUTRAL} border-box!important}}'),
 ('5  Bright edge','Stronger 2px colour edge, no glow',
  f'{BEF}{{display:none!important}}{CARD}{{border-width:2px!important;background:linear-gradient(#000,#000) padding-box,linear-gradient(140deg,#7E4100,color-mix(in srgb,#7E4100 30%,rgba(255,255,255,.1)) 35%,color-mix(in srgb,#007390 30%,rgba(255,255,255,.1)) 65%,#007390) border-box!important}}'),
 ('6  Pearl','No colour: soft depth, lit from the top',
  f'{BEF}{{display:block!important;background:linear-gradient(180deg,transparent 0,transparent 30%,rgba(7,9,13,.0) 30%,#0D1118 100%)!important;opacity:1}}{CARD}{{background:linear-gradient(#000,#000) padding-box,{NEUTRAL} border-box!important}}{SH}{{box-shadow:0 1px 0 rgba(255,255,255,.04),0 18px 40px -22px rgba(255,255,255,.55),inset 0 1px 0 #000!important}}'),
]
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22)
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,'');gfonts.use(pg)
    pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3500)
    pg.evaluate("const d=document.querySelector('.dpb');scrollTo(0,d.getBoundingClientRect().top+scrollY-80)");pg.wait_for_timeout(400)
    for i,(n,d,css) in enumerate(V):
        pg.evaluate("css=>{let s=document.getElementById('mockv');if(!s){s=document.createElement('style');s.id='mockv';document.head.appendChild(s)}s.textContent=css}",css+BARS);pg.wait_for_timeout(300)
        p=f'/tmp/ks/glowb_{i}.png';pg.screenshot(path=p,clip={'x':0,'y':0,'width':390,'height':470});shots.append((n,d,p))
    print([e for e in errs if 'ERR_FAILED' not in e]);ctx.close();b.close()
W,H=390*2,470*2;cols=3;pad=24;top=86
G=Image.new('RGB',(cols*W+(cols+1)*pad,2*(H+top)+3*pad),(214,217,224));dr=ImageDraw.Draw(G)
for i,(n,d,p) in enumerate(shots):
    x=pad+(i%cols)*(W+pad);y=pad+(i//cols)*(H+top+pad)
    dr.text((x+4,y),n,font=font,fill=(20,22,28));dr.text((x+4,y+42),d,font=small,fill=(80,84,94))
    G.paste(Image.open(p),(x,y+top))
G.resize((G.width//2,G.height//2)).save('/tmp/ks/glow_mock3.png')
