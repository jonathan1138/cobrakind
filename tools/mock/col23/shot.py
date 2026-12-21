import sys,os,json
sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
exec(open('/tmp/bk/bx.py').read().split('with sync_playwright()')[0].split('from playwright.sync_api import sync_playwright')[1])
S="html body #app .pubk .bkrow3>.bkcol>section.bkall2:is(#zz#zz#zz#zz#zz,section)"
V=[('1 Now (plum)',None),
 ('2 Midnight teal','background:linear-gradient(160deg,#0f3b44,#0b2229)!important'),
 ('3 Deep ocean','background:linear-gradient(160deg,#123a63,#0b1d36)!important'),
 ('4 Gunmetal','background:linear-gradient(160deg,#2c3442,#1b212b)!important'),
 ('5 Navy to teal','background:linear-gradient(135deg,#1c2b4d,#0f3d45)!important'),
 ('6 Indigo night','background:linear-gradient(160deg,#262e5c,#151a36)!important'),
 ('7 Forest night','background:linear-gradient(160deg,#16362e,#0c1d19)!important'),
 ('8 Espresso','background:linear-gradient(160deg,#2d241d,#18130f)!important'),
 ('9 Frosted glass','background:rgba(255,255,255,.07)!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.16)!important'),
 ('10 Cyan glass','background:rgba(103,232,249,.09)!important;box-shadow:inset 0 0 0 1px rgba(103,232,249,.35)!important'),
 ('11 Gold glass','background:rgba(245,184,46,.08)!important;box-shadow:inset 0 0 0 1px rgba(245,184,46,.38)!important'),
 ('12 Ink with gold top edge','background:#121a2b!important;box-shadow:inset 0 3px 0 #F5B82E!important')]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#baskets',2500)
    pg.evaluate("()=>{if(window.pfTabTap)pfTabTap()}");pg.wait_for_timeout(900)
    ims=[]
    for k,(n,c) in enumerate(V):
        pg.evaluate("c=>{let s=document.getElementById('mkcol');if(!s){s=document.createElement('style');s.id='mkcol';document.head.appendChild(s)}s.textContent=c}",(S+'{'+c+'}') if c else '')
        pg.wait_for_timeout(250);el=pg.query_selector('#app .pubk .bkrow3>.bkcol.bkc1');p=f'/tmp/ks/c23_{k}.png';el.screenshot(path=p);ims.append((n,p))
    ctx.close();b.close()
W1,H1=Image.open(ims[0][1]).size;cols=3;rows=(len(ims)+cols-1)//cols
S2=Image.new('RGB',(cols*(W1+30)+30,rows*(H1+70)+20),(250,250,250));d=ImageDraw.Draw(S2)
try:F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
except Exception:F=None
for k,(n,p) in enumerate(ims):
    x=30+(k%cols)*(W1+30);y=20+(k//cols)*(H1+70);d.text((x,y),n,fill='black',font=F);S2.paste(Image.open(p),(x,y+40))
S2.save('/home/claude/cobrakind/tools/mock/col23/mock.png');print(S2.size)
