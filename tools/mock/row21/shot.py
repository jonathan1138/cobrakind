import sys,json,time
sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
src=open('/tmp/bk/bl2.py').read().split('with sync_playwright()')[0]
exec(src)
B="html body #app .blpg details.pcard"
Z=":is(#zz#zz#zz#zz#zz,div)"
V=[('1 Now (graphite)',None,None),
 ('2 Charcoal black','#15181e','#1f232b'),
 ('3 Slate grey','#2e3440','#3a4150'),
 ('4 Deep navy (darker than sheet)','#111a2e','#1a2540'),
 ('5 Indigo','#24264a','#2f325e'),
 ('6 Steel blue','#26374d','#31465f'),
 ('7 Warm bronze (like All my stuff)','#2e2417','#3b2f1e'),
 ('8 Plum','#2a2035','#362a44'),
 ('9 Teal-grey','#1f3236','#284045'),
 ('10 Light slate (clear contrast)','#36405a','#434e6b'),
 ('11 Cocoa','#2b2320','#382e2a'),
 ('12 Black glass','#0c1018','#161c27')]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#me-posts',2500)
    pg.evaluate("()=>{if(window.pfTabTap)pfTabTap()}");pg.wait_for_timeout(900)
    ims=[]
    for k,(n,row,hd) in enumerate(V):
        css='' if not row else f"{B}>.pcb{Z}{{background:{row}!important}}{B} .mkgh{Z}{{background:{hd}!important}}"
        pg.evaluate("c=>{let s=document.getElementById('mkrow');if(!s){s=document.createElement('style');s.id='mkrow';document.head.appendChild(s)}s.textContent=c}",css)
        pg.wait_for_timeout(200);el=pg.query_selector('#app .blpg details.pcard');p=f'/tmp/ks/row_{k}.png';el.screenshot(path=p);ims.append((n,p))
    ctx.close();b.close()
W1,H1=Image.open(ims[0][1]).size;cols=3;rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*(W1+30)+30,rows*(H1+70)+20),(250,250,250));d=ImageDraw.Draw(S)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
for k,(n,p) in enumerate(ims):
    x=30+(k%cols)*(W1+30);y=20+(k//cols)*(H1+70);d.text((x,y),n,fill='black',font=F);S.paste(Image.open(p),(x,y+40))
S.save('/home/claude/cobrakind/tools/mock/row21/mock.png');print(S.size)
