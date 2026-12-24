# Mock only: phone listing page order. NOW = photo first; A = title + price above the photo; B = whole header card above the photo.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
import io
from PIL import Image,ImageDraw
D='tools/mock/dec24/listing/'
C=open(D+'listing.css').read()
Z='#zz'*90
X=f"""html body #app .ckttl:is({Z},div){{order:1;padding:2px 2px 10px}}
html body #app .ckttl h1:is({Z},h1){{margin:0!important;font-size:24px!important;line-height:1.15!important;color:var(--n-t1)!important}}
html body #app .ckttl .ppprice:is({Z},div){{margin:4px 0 0!important}}
html body #app .ckttl .ppprice b:is({Z},b){{color:var(--n-t1)!important}}
html body #app .ckttl .ppprice span:is({Z},span){{color:var(--n-t2)!important}}
html body #app .ckhide:is({Z},h1,div){{display:none!important}}
"""
JS="""v=>{const g=[...document.querySelectorAll('.ppg')].find(x=>x.getBoundingClientRect().height>0&&x.offsetParent),r=g.querySelector('.ppR'),h=g.querySelector('.pphead');
const ro=n=>[...r.children].forEach(c=>c.style.setProperty('order',n,'important'));
if(v=='B'){ro('4')}
if(v=='A'){const t=document.createElement('div');t.className='ckttl';const h1=h.querySelector('h1'),p=h.querySelector('.ppprice');t.append(h1.cloneNode(true),p.cloneNode(true));h1.classList.add('ckhide');p.classList.add('ckhide');g.querySelector('.ppL').prepend(t);ro('2')}
scrollTo(0,0)}"""
names={'now':'NOW - photo first','A':'A - title + price, then photo','B':'B - whole card, then photo'}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for L in (False,True):
        ims=[]
        for v in ('now','A','B'):
            ctx,pg,errs=page(b,True,L,SEED+';'+IMG+W)
            pg.goto(BASE+'#g-nes-46');pg.wait_for_timeout(3000);pg.click('.hmc.b.dpc');pg.wait_for_timeout(2500)
            pg.add_style_tag(content=C+X);pg.evaluate(JS,v);pg.wait_for_timeout(500)
            ims.append(Image.open(io.BytesIO(pg.screenshot())));ctx.close()
        w,h=ims[0].size;sc=.5;PW,PH=int(w*sc),int(h*sc)
        o=Image.new('RGB',(PW*3+40,PH+40),'#777');d=ImageDraw.Draw(o)
        for j,im in enumerate(ims):
            d.text((10+j*(PW+10),12),names[('now','A','B')[j]]+(' - light' if L else ' - dark'),fill='white');o.paste(im.resize((PW,PH)),(10+j*(PW+10),32))
        o.save(D+f"order_{'light' if L else 'dark'}.png")
