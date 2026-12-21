import sys,os,json
sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
exec(open('/tmp/bk/bx.py').read().split('with sync_playwright()')[0].split('from playwright.sync_api import sync_playwright')[1])
S="html body #app .pubk .bkrow3>.bkcol>section.bkall2:is(#zz#zz#zz#zz#zz,section)"
V=[('1 Now (teal slate)',None),
 ('2 Deep navy','background:#16223d!important'),
 ('3 Graphite','background:#1f2329!important'),
 ('4 Midnight gradient','background:linear-gradient(160deg,#22355c,#131c33)!important'),
 ('5 Gold glow','background:linear-gradient(150deg,color-mix(in srgb,#F5B82E 22%,#18223a),#18223a 70%)!important'),
 ('6 Cyan glow','background:linear-gradient(150deg,color-mix(in srgb,#67E8F9 18%,#18223a),#18223a 70%)!important'),
 ('7 Gold to cyan (brand)','background:linear-gradient(120deg,color-mix(in srgb,#F5B82E 18%,#18223a),#18223a 50%,color-mix(in srgb,#67E8F9 18%,#18223a))!important'),
 ('8 Deep emerald','background:linear-gradient(160deg,#16402f,#0f2620)!important'),
 ('9 Plum','background:linear-gradient(160deg,#352448,#1d1529)!important'),
 ('10 Black glass','background:#0c1018!important'),
 ('11 Steel blue','background:linear-gradient(160deg,#2b4460,#1a2a3d)!important'),
 ('12 Warm bronze','background:linear-gradient(160deg,#3d2f1c,#221a10)!important')]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#baskets',2500)
    pg.evaluate("()=>{if(window.pfTabTap)pfTabTap()}");pg.wait_for_timeout(900)
    ims=[]
    for k,(n,c) in enumerate(V):
        pg.evaluate("c=>{let s=document.getElementById('mkcol');if(!s){s=document.createElement('style');s.id='mkcol';document.head.appendChild(s)}s.textContent=c}",(S+'{'+c+'}') if c else '')
        pg.wait_for_timeout(250);el=pg.query_selector('#app .pubk .bkrow3>.bkcol.bkc1');p=f'/tmp/ks/col_{k}.png';el.screenshot(path=p);ims.append((n,p))
    ctx.close();b.close()
W1,H1=Image.open(ims[0][1]).size;cols=3;rows=(len(ims)+cols-1)//cols
S2=Image.new('RGB',(cols*(W1+30)+30,rows*(H1+70)+20),(250,250,250));d=ImageDraw.Draw(S2)
try:F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
except Exception:F=None
for k,(n,p) in enumerate(ims):
    x=30+(k%cols)*(W1+30);y=20+(k//cols)*(H1+70);d.text((x,y),n,fill='black',font=F);S2.paste(Image.open(p),(x,y+40))
S2.save('/home/claude/cobrakind/tools/mock/col21/mock.png');print(S2.size)
