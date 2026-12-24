# Mock only: light-mode basket card colours in blue, same top-left-light shading, with the card's own controls tinted to match.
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
VS=[('now  cream to honey',''),
 ('B1  sky: #EEF5FD to #CFE1F6',V('linear-gradient(160deg,#EEF5FD,#CFE1F6)','rgba(20,70,140,.10)','rgba(20,70,140,.22)')),
 ('B2  powder: #F1F6FC to #D6E3F2',V('linear-gradient(160deg,#F1F6FC,#D6E3F2)','rgba(30,70,120,.10)','rgba(30,70,120,.22)')),
 ('B3  cornflower: #EAF1FE to #C3D6F7',V('linear-gradient(160deg,#EAF1FE,#C3D6F7)','rgba(30,70,170,.11)','rgba(30,70,170,.24)')),
 ('B4  ocean: #E8F3F9 to #C6E0EE',V('linear-gradient(160deg,#E8F3F9,#C6E0EE)','rgba(10,80,120,.11)','rgba(10,80,120,.24)'))]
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
    sheet(shots(b,False,'#baskets','.bkhubg'),'blue_desktop_baskets.png',.6)
    sheet(shots(b,False,'#basket-zb','.pfw>section.pfb'),'blue_desktop_basket.png',.75)
    sheet(shots(b,True,'#baskets','section.bkall2'),'blue_phone_baskets.png',.42)
