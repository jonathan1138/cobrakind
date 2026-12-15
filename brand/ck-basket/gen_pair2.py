import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
svg=open('/tmp/ckmark.svg').read().replace(' width="30" height="30"','')
# the CK logo facing left: only the snake is mirrored about the board's centre line, so wants stay gold on the left, offers blue on the right
d=svg.index('</defs>')+7;a=svg.index('<g transform="translate(0 -1.6)">');b=svg.index('<g clip-path="url(#cklfr)">');e=svg.rindex('</svg>')
M='<g transform="translate(64 0) scale(-1 1)">'
logoL=svg[:d]+M+svg[d:a]+'</g>'+svg[a:b]+M+svg[b:e]+'</g></svg>'
open('ck-logo-faces-left.svg','w').write(logoL)
basketR=open('variants/deep-bowl-handle-faces-left.svg').read()
logoR=svg
CSS="""#pc{display:inline-flex;flex-direction:column;border-radius:28px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.25)}
#pc .half{display:flex;align-items:center;justify-content:center;gap:34px;padding:34px 54px 26px;position:relative}
#pc .half svg{width:230px;height:230px}#pc .cap{position:absolute;left:22px;top:16px;font:600 13px Inter,sans-serif;letter-spacing:.04em;text-transform:uppercase;opacity:.6}
#pc .nm{display:flex;justify-content:center;gap:34px;padding:0 54px 24px;font:600 13px Inter,sans-serif;opacity:.75}#pc .nm span{width:230px;text-align:center}"""
def card(theme):
    bk=basketR.replace('CLIP','pb').replace('class="ckmark cbv"','class="ckmark"')
    lg=logoR.replace('ckl','pl')
    return f'<div id="pc"><div class="half"><span class="cap">{theme}</span>{lg}{bk}</div><div class="nm"><span>CK logo · faces right</span><span>CK basket · faces left</span></div></div>'
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for LT in [False,True]:
        ctx,pg,errs=page(b,False,LT,'');pg.set_viewport_size({'width':900,'height':700})
        pg.goto(BASE+'#baskets');pg.wait_for_timeout(2500);pg.add_style_tag(content=CSS+("#pc{background:#0F1626}" if not LT else "#pc{background:#0B0904}")+"#pc,#pc .cap,#pc .nm{color:#E7ECF3!important}#pc .half svg:first-of-type{width:205px;height:205px}")
        pg.evaluate("h=>{document.body.innerHTML='<div style=\"padding:30px\">'+h+'</div>';scrollTo(0,0)}",card('Light' if LT else 'Dark'))
        pg.wait_for_timeout(300);pg.locator('#pc').screenshot(path='/tmp/ks/pair_%s.png'%('l' if LT else 'k'));ctx.close()
    b.close()
from PIL import Image
k=Image.open('/tmp/ks/pair_k.png');l=Image.open('/tmp/ks/pair_l.png')
W=max(k.width,l.width)+60;c=Image.new('RGB',(W,k.height+l.height+90),(200,203,210));c.paste(k,(30,30));c.paste(l,(30,k.height+60))
c.save('/home/claude/work/ckb/CK logo and basket.png');print(c.size)
