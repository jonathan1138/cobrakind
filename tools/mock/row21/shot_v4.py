import sys,json,time
sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
exec(open('/tmp/bk/bl2.py').read().split('with sync_playwright()')[0])
B="html body #app .blpg details.pcard";Z=":is(#zz#zz#zz#zz#zz,div)";ZS=":is(#zz#zz#zz#zz#zz,summary)"
base=f"{B}>.pcb{Z}{{background:#111a2e!important}}{B} .mkgh{Z}{{background:#323743!important}}"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#me-posts',2500)
    pg.evaluate("()=>{if(window.pfTabTap)pfTabTap()}");pg.wait_for_timeout(900)
    sheet=pg.evaluate("()=>{const s=document.querySelector('#app .pfh.pug');return getComputedStyle(s).backgroundColor}");print('sheet',sheet)
    out=[]
    for k,(n,css) in enumerate([('4 as mocked',base),('4 with My wants / My haves in the sheet colour',base+f"{B}>summary{ZS}{{background:{sheet}!important}}")]):
        pg.evaluate("c=>{let s=document.getElementById('mkrow');if(!s){s=document.createElement('style');s.id='mkrow';document.head.appendChild(s)}s.textContent=c}",css);pg.wait_for_timeout(250)
        p=f'/tmp/ks/v4_{k}.png';pg.screenshot(path=p);out.append((n,p))
    ctx.close();b.close()
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
S=Image.new('RGB',(2*820+40,1800),(250,250,250));d=ImageDraw.Draw(S)
for k,(n,p) in enumerate(out):x=20+k*840;d.text((x,15),n,fill='black',font=F);S.paste(Image.open(p).resize((780,1688)),(x,60))
S.save('/home/claude/cobrakind/tools/mock/row21/v4_sheethead.png')
