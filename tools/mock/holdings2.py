# Dec 16 mock: Holdings pull-up card (basket page, phone, light) - lines to the card edges; grey vs white
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
I=lambda r:{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1}
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[I(r) for r in ['pm:1062','g:snes:1674','g:nes:334']]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
L='html[data-theme=light] body'
EXT=f"{L} .pfh .pfscroll>.bxsp.pfsplit{{margin-left:-14px!important;margin-right:-14px!important;padding-left:14px!important;padding-right:14px!important}}"
WHITE=(f"{L} .pfw>.pfh.pfh{{background:#000!important}}"
       f"{L} .pfh .bxsvw .bxsv>*{{box-shadow:inset 0 0 0 1px rgba(255,255,255,.12)}}")
GREYHEAD=(WHITE+f"{L} .pfw>.pfh.pfh{{background:linear-gradient(#16171b,#16171b) top/100% var(--hh,150px) no-repeat,#000!important}}")
V0=[('1  Now, lines to the edge','Grey card as today; the line under the filters and the divider reach the card edges',EXT),
   ('2  White card','The whole card white, like the market card; lines to the edge',EXT+WHITE),
   ('3  Grey top, white list','Holdings and filters on grey, the list on white, like the market card headers',EXT+GREYHEAD)]
PREV_GREY=f"{L} .pfh .pfsplit>.bxsvw{{background:#16171b!important;margin:-1px -14px 0 0;padding-right:14px}}"
CARD_POP=f"{L} .pfh .bxsvw .bxsv>*{{box-shadow:inset 0 0 0 1px rgba(255,255,255,.16),0 6px 18px -6px rgba(255,255,255,.35)!important}}"
V=[('A  White list, grey preview','List on white; the preview column grey so its white card stands out',EXT+WHITE+PREV_GREY),
   ('B  All white, card lifted','Everything white; the preview card gets a grey edge and a soft shadow',EXT+WHITE+CARD_POP),
   ('C  Grey top and preview','Header and preview on grey, the list on white',EXT+GREYHEAD+PREV_GREY)]
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',21)
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,INIT);gfonts.use(pg)
    pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3500)
    pg.evaluate("const p=document.querySelector('.pfh');p.scrollIntoView({block:'start'});scrollBy(0,-130)");pg.wait_for_timeout(800)
    hh=pg.evaluate("(()=>{const p=document.querySelector('.pfh'),s=p.querySelector('.pfsplit');return Math.round(s.getBoundingClientRect().top-p.getBoundingClientRect().top)})()")
    for i,(n,d,css) in enumerate(V):
        css=css.replace('var(--hh,150px)',f'{hh}px')
        pg.evaluate("css=>{let s=document.getElementById('mockv');if(!s){s=document.createElement('style');s.id='mockv';document.head.appendChild(s)}s.textContent=css}",css);pg.wait_for_timeout(400)
        p=f'/tmp/ks/hm2_{i}.png';pg.screenshot(path=p,clip={'x':0,'y':50,'width':390,'height':560});shots.append((n,d,p))
    print([e for e in errs if 'ERR_FAILED' not in e]);ctx.close();b.close()
W,H=780,1120;pad=24;top=96
G=Image.new('RGB',(3*W+4*pad,H+top+2*pad),(214,217,224));dr=ImageDraw.Draw(G)
for i,(n,d,p) in enumerate(shots):
    x=pad+i*(W+pad);y=pad
    dr.text((x+4,y),n,font=font,fill=(20,22,28))
    import textwrap
    for k,line in enumerate(textwrap.wrap(d,62)):dr.text((x+4,y+40+k*26),line,font=small,fill=(80,84,94))
    G.paste(Image.open(p),(x,y+top))
G.resize((G.width//2,G.height//2)).save('/tmp/ks/hold_mock2.png')
