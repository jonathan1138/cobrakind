# Dec 16 mock: bring the item header card into the board's colour, subtly (light mode, phone). Glow toned down in all.
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
L='html[data-theme=light] body'
BB=f'{L} :is(.hmbook,#zzv#zzv#zzv)::before'
H=f'{L} #app .w:has(>.book.gbk) .ghead.ghead'
A,C='#B36900','#1BA4C5'   # soft amber / cyan sources
SA,SC='#7E4100','#007390' # true marigold / cyan sources
def strip(op,h,wash):
    return (f"display:block!important;content:'';position:absolute;inset:0 0 auto 0!important;height:{h}px;border-radius:22px 22px 0 0;pointer-events:none;"
            f"background:linear-gradient(90deg,color-mix(in srgb,{SA} {op}%,transparent),color-mix(in srgb,{SC} {op}%,transparent)) top/100% 3px no-repeat,"
            f"linear-gradient(90deg,color-mix(in srgb,{A} {wash}%,transparent),color-mix(in srgb,{C} {wash}%,transparent)) top/100% {h}px no-repeat!important;"
            f"-webkit-mask-image:linear-gradient(#000 3px,rgba(0,0,0,.85) 4px,transparent);mask-image:linear-gradient(#000 3px,rgba(0,0,0,.85) 4px,transparent)")
BASE_CSS=(f"{BB}{{{strip(75,56,6)}}}"
          f"{L} .dpb .mapcta.mapcta{{box-shadow:-5px 0 12px -7px color-mix(in srgb,{A} 35%,transparent),5px 0 12px -7px color-mix(in srgb,{C} 35%,transparent)!important}}"
          f"{H}{{position:relative}}{H}>*{{position:relative}}")
V=[
 ('1  Board only','Today\'s strip, toned down; header stays white',''),
 ('2  Strip moves up','The strip sits on the header\'s top edge; board plain',
  f"{H}::before{{{strip(75,60,6)}}}{BB}{{display:none!important}}"),
 ('3  Echo','A fainter strip on the header too, so both cards share it',
  f"{H}::before{{{strip(45,40,3)}}}"),
 ('4  Header wash','No bar on the header, just a whisper of warm-to-cool light',
  f"{H}::before{{display:block;content:'';position:absolute;inset:0 0 auto 0;height:150px;border-radius:22px 22px 0 0;pointer-events:none;background:linear-gradient(90deg,color-mix(in srgb,{A} 7%,transparent),transparent 45%,transparent 55%,color-mix(in srgb,{C} 7%,transparent));-webkit-mask-image:linear-gradient(#000,transparent);mask-image:linear-gradient(#000,transparent)}}"),
 ('5  Figures band','The price figures row gets a faint marigold-to-cyan band',
  f"{L} #app .ghead .figs.figs{{background:linear-gradient(90deg,color-mix(in srgb,{A} 8%,transparent),color-mix(in srgb,{A} 3%,transparent) 45%,color-mix(in srgb,{C} 3%,transparent) 55%,color-mix(in srgb,{C} 8%,transparent))!important;border-radius:14px;border-color:transparent!important}}"),
 ('6  Tab glow','The selected tab picks up the colour, in place of grey',
  f"{L} #app .ghead .giseg button.on.on{{background:linear-gradient(90deg,color-mix(in srgb,{A} 9%,#000),color-mix(in srgb,{C} 9%,#000)) padding-box,linear-gradient(90deg,color-mix(in srgb,{SA} 45%,transparent),color-mix(in srgb,{SC} 45%,transparent)) border-box!important;border:1px solid transparent!important;box-shadow:none!important}}"),
]
V4=V[3][2];V5=V[4][2]
V=[('4 + 5','Header wash and figures band together',V4+V5),('4 + 5, scrolled','Same, with the board pulled up under it',V4+V5)]
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22)
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,'');gfonts.use(pg)
    pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3500)
    pg.evaluate("scrollTo(0,0)");pg.wait_for_timeout(800)
    for i,(n,d,css) in enumerate(V):
        sy=0 if i==0 else 260
        pg.evaluate("css=>{let s=document.getElementById('mockv');if(!s){s=document.createElement('style');s.id='mockv';document.head.appendChild(s)}s.textContent=css}",BASE_CSS+css);pg.evaluate("y=>scrollTo(0,y)",sy);pg.wait_for_timeout(500)
        p=f'/tmp/ks/hd45_{i}.png';pg.screenshot(path=p,clip={'x':0,'y':50,'width':390,'height':640});shots.append((n,d,p))
    print([e for e in errs if 'ERR_FAILED' not in e]);ctx.close();b.close()
W,Hh=390*2,640*2;cols=2;pad=24;top=86
G=Image.new('RGB',(cols*W+(cols+1)*pad,(Hh+top)+2*pad),(214,217,224));dr=ImageDraw.Draw(G)
for i,(n,d,p) in enumerate(shots):
    x=pad+(i%cols)*(W+pad);y=pad+(i//cols)*(Hh+top+pad)
    dr.text((x+4,y),n,font=font,fill=(20,22,28));dr.text((x+4,y+42),d,font=small,fill=(80,84,94))
    G.paste(Image.open(p),(x,y+top))
G.resize((G.width//2,G.height//2)).save('/tmp/ks/head_45.png')
