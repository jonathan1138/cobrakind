import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
R=['pm:829','g:snes:1674','g:nes:334','g:snes:1671','g:snes:1887']
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1} for r in R]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
# light colours are written pre-flip (the light theme inverts the page): #000 shows white, #1D1E22 shows a mid grey, #141518 a pale grey
def css(lt,o):
    W='#000' if lt else 'color-mix(in srgb,var(--pg) 86%,#fff)'
    G='#1D1E22' if lt else 'color-mix(in srgb,var(--pg) 93%,#fff)'
    G2='#141518' if lt else 'color-mix(in srgb,var(--pg) 96%,#fff)'
    B='rgba(255,255,255,.22)';B2='rgba(255,255,255,.12)'
    base="html body .pfw .pfr::after{display:none!important}"
    if o=='A':  # grey tray, white cards floating
        return base+f"""html body .pfw>.pfh{{background:{G}!important;box-shadow:inset 0 0 0 1px {B},0 6px 18px rgba({'255,255,255,.08' if lt else '0,0,0,.35'})!important}}
html body .pfw .pfr,html body .pfw .pfrf{{background:{W}!important}}html body .pfw .pfr{{box-shadow:0 1px 3px rgba({'255,255,255,.12' if lt else '0,0,0,.4'})!important;margin-bottom:8px!important}}"""
    if o=='B':  # white sheet, list sits in a grey well
        return base+f"""html body .pfw>.pfh{{background:{W}!important;box-shadow:inset 0 0 0 1px {B},0 6px 18px rgba({'255,255,255,.08' if lt else '0,0,0,.35'})!important}}
html body .pfw .pflist,html body .pfw .pfscroll .pflist{{background:{G2}!important;border-radius:16px;padding:8px!important;margin:0!important;box-shadow:inset 0 0 0 1px {B2}}}
html body .pfw .pfr,html body .pfw .pfrf{{background:{W}!important}}html body .pfw .pfr{{box-shadow:0 0 0 1px {B2}!important;margin-bottom:6px!important}}"""
    if o=='C':  # grey header band like market cards, white table below with dividers
        return base+f"""html body .pfw>.pfh{{background:{G2}!important;box-shadow:inset 0 0 0 1px {B},0 6px 18px rgba({'255,255,255,.08' if lt else '0,0,0,.35'})!important}}
html body .pfw .pflist{{background:{W}!important;border-top:1px solid {B2};padding-top:0!important}}
html body .pfw .pfr,html body .pfw .pfrf{{background:{W}!important;border-radius:0!important}}html body .pfw .pfr{{margin:0!important;border-bottom:1px solid {B2}!important}}"""
    if o=='D':  # grey frame with a white inner card holding the list
        return base+f"""html body .pfw>.pfh{{background:{G}!important;box-shadow:inset 0 0 0 1px {B},0 6px 18px rgba({'255,255,255,.08' if lt else '0,0,0,.35'})!important}}
html body .pfw .pflist{{background:{W}!important;border-radius:14px;margin:0!important;padding:2px 12px!important;box-shadow:inset 0 0 0 1px {B2}}}
html body .pfw .pfr,html body .pfw .pfrf{{background:{W}!important;border-radius:0!important}}html body .pfw .pfr{{margin:0!important;border-bottom:1px solid {B2}!important}}html body .pfw .pfr:last-child{{border-bottom:0!important}}"""
OPTS=[('A','Grey tray, white cards float on it'),('B','White sheet, list in a grey well'),('C','Grey header band, white table'),('D','Grey frame, one white inner card')]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    rows=[]
    for LT in [True,False]:
        ctx,pg,errs=page(b,True,LT,INIT);row=[]
        for k,l in OPTS:
            pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(2600);pg.add_style_tag(content=css(LT,k))
            pg.wait_for_timeout(300);y=pg.evaluate("document.querySelector('.pfacts').getBoundingClientRect().top")
            pg.screenshot(path='/tmp/ks/ho.png',clip={'x':0,'y':y,'width':390,'height':560});im=Image.open('/tmp/ks/ho.png')
            c=Image.new('RGB',(im.width,im.height+60),(255,255,255) if LT else (14,21,36));ImageDraw.Draw(c).text((16,14),'%s · %s'%(k,l),font=f,fill=(20,20,20) if LT else (230,230,230));c.paste(im,(0,60));row.append(c)
        rows.append(row);ctx.close()
    W=rows[0][0].width;H=rows[0][0].height
    o=Image.new('RGB',(4*W+50,2*H+20),(150,150,150))
    for r,row in enumerate(rows):
        for k,im in enumerate(row):o.paste(im,(k*(W+16),r*(H+20)))
    o.resize((o.width*6//10,o.height*6//10)).save('/tmp/ks/holdings_options.png')
