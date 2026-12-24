# Mock only: desktop item page with Post a want / Post a sell beside the info bar (A right, B left).
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
import io
from PIL import Image,ImageDraw
D='tools/mock/dec24/item/'
C=open(D+'item.css').read()
Z='#zz'*90
JS="""side=>{const h=document.querySelector('.ghead'),f=h.querySelector('.figs'),g=h.querySelector('.gpost');const I=(e,k,v)=>e.style.setProperty(k,v,'important');
const gw=g.getBoundingClientRect().width,fr=f.getBoundingClientRect();
I(f,'width',(fr.width-gw-20)+'px');I(f,'box-sizing','border-box');if(side=='L')I(f,'margin-left',(gw+20)+'px');
const f2=f.getBoundingClientRect();I(g,'position','absolute');I(g,'margin','0');I(g,'left','0px');I(g,'top','0px');I(g,'right','auto');I(g,'transform','none');
const g0=g.getBoundingClientRect();const gh=g0.height;
const tx=(side=='R'?fr.right-gw:fr.left)-g0.left, ty=f2.top+(f2.height-gh)/2-g0.top;
I(g,'left',tx+'px');I(g,'top',ty+'px');}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for L in (False,True):
        ims=[]
        for v in ('now','A','B'):
            ctx,pg,errs=page(b,False,L,SEED+';'+IMG+W);pg.set_viewport_size({'width':1300,'height':900})
            pg.goto(BASE+'#g-nes-46');pg.wait_for_timeout(3500)
            pg.add_style_tag(content=C)
            if v!='now':pg.evaluate(JS,'R' if v=='A' else 'L')
            pg.wait_for_timeout(300)
            ims.append((v,Image.open(io.BytesIO(pg.screenshot(clip={'x':0,'y':60,'width':1300,'height':560})))));ctx.close()
        w,h=ims[0][1].size;o=Image.new('RGB',(w+20,(h+30)*3+10),'#777');d=ImageDraw.Draw(o)
        names={'now':'NOW (proposed colours, buttons top right)','A':'A - buttons right of the info bar','B':'B - buttons left of the info bar'}
        for j,(v,im) in enumerate(ims):
            y=10+j*(h+30);d.text((14,y),names[v]+(' - light' if L else ' - dark'),fill='white');o.paste(im,(10,y+18))
        o=o.resize((o.width*3//4,o.height*3//4));o.save(D+f"post_{'light' if L else 'dark'}.png")
