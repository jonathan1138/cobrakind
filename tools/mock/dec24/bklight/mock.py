# Mock only: light-mode basket card colours in the marigold hue, with the card's own controls tinted to match.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
import io
from PIL import Image,ImageDraw
D='/home/claude/cobrakind/tools/mock/dec24/bklight/'
Z='#zz'*50
CARD=':is(section.bkall2,.bkhubg>div.bkhc,.bmcards>.bmc,.pfw>section.pfb,.bxsh2.bxhero)'
def V(bg,ctl,line,chip=None):
    c=f"html body #app {CARD}:is({Z},section,div){{background:{bg}!important}}"
    c+=f"html body #app {CARD} :is(.pfmore>summary,.pfgear,.pfrg>button.on,.pfrg>button[aria-pressed=true]):is({Z},summary,button){{background:{ctl}!important}}"
    c+=f"html body #app {CARD} :is(.pfacts>button,.bkall2 .pbtn,.bkacts>button,a.pbtn):is({Z},button,a){{border-color:{line}!important;background:transparent!important}}"
    if chip:c+=f"html body #app {CARD} .pfch:is({Z},span,b){{background:{chip}!important}}"
    return c
VS=[('now  #E0D4CC',''),
 ('1  warm sand #EDE2D2, controls in sand',V('#EDE2D2','rgba(120,80,30,.10)','rgba(120,80,30,.22)')),
 ('2  marigold cream #F6E9CC',V('#F6E9CC','rgba(150,100,10,.12)','rgba(150,100,10,.26)')),
 ('3  honey #F1DDB2',V('#F1DDB2','rgba(130,85,0,.13)','rgba(130,85,0,.28)')),
 ('4  cream to honey (top left light)',V('linear-gradient(160deg,#FAF1DD,#EFD9A9)','rgba(130,85,0,.12)','rgba(130,85,0,.26)')),
 ('5  apricot #F3DFCB',V('#F3DFCB','rgba(140,80,30,.11)','rgba(140,80,30,.24)'))]
def shots(b,ph,route,sel):
    out=[]
    for n,css in VS:
        ctx,pg,errs=page(b,ph,True,SEED+';'+IMG+W)
        pg.goto('http://ck.test/index.html'+route);pg.wait_for_timeout(3200)
        if css:pg.add_style_tag(content=css);pg.wait_for_timeout(200)
        r=pg.evaluate("s=>{const e=document.querySelector(s);e.scrollIntoView({block:'center'});const q=e.getBoundingClientRect();return [q.left,q.top,q.width,q.height]}",sel)
        x,y,w,h=r
        out.append((n,Image.open(io.BytesIO(pg.screenshot(clip={'x':max(0,x-12),'y':max(0,y-12),'width':w+24,'height':h+24})))));ctx.close()
    return out
def sheet(cells,name,sc):
    PW=max(i.width for _,i in cells);H=sum(i.height+30 for _,i in cells)
    o=Image.new('RGB',(PW+20,H+10),'#8a8a8a');d=ImageDraw.Draw(o);yy=6
    for n,i in cells:d.text((12,yy),n,fill='white');o.paste(i,(10,yy+20));yy+=i.height+30
    o=o.resize((int(o.width*sc),int(o.height*sc)));o.save(D+name)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    sheet(shots(b,False,'#basket-zb','.pfw>section.pfb'),'desktop_basket.png',.75)
    sheet(shots(b,True,'#basket-zb','.pfw>section.pfb'),'phone_basket.png',.42)
    sheet(shots(b,True,'#baskets','section.bkall2'),'phone_baskets.png',.42)
