exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
S="html:not([data-theme=light]) body #app section.bkall2:is(#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz,section)"
G=lambda a,b,d=160:f'background:linear-gradient({d}deg,{a},{b})!important'
V=[('Now: midnight teal',None),
 # earlier rounds
 ('Deep navy','background:#16223d!important'),('Graphite','background:#1f2329!important'),('Midnight gradient',G('#22355c','#131c33')),
 ('Gold glow','background:linear-gradient(150deg,color-mix(in srgb,#F5B82E 22%,#18223a),#18223a 70%)!important'),
 ('Cyan glow','background:linear-gradient(150deg,color-mix(in srgb,#67E8F9 18%,#18223a),#18223a 70%)!important'),
 ('Gold to cyan','background:linear-gradient(120deg,color-mix(in srgb,#F5B82E 18%,#18223a),#18223a 50%,color-mix(in srgb,#67E8F9 18%,#18223a))!important'),
 ('Deep emerald',G('#16402f','#0f2620')),('Plum',G('#352448','#1d1529')),('Black glass','background:#0c1018!important'),
 ('Steel blue',G('#2b4460','#1a2a3d')),('Warm bronze',G('#3d2f1c','#221a10')),('Deep ocean',G('#123a63','#0b1d36')),
 ('Gunmetal',G('#2c3442','#1b212b')),('Navy to teal',G('#1c2b4d','#0f3d45',135)),('Indigo night',G('#262e5c','#151a36')),
 ('Forest night',G('#16362e','#0c1d19')),('Espresso',G('#2d241d','#18130f')),
 ('Frosted glass','background:rgba(255,255,255,.07)!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.16)!important'),
 ('Cyan glass','background:rgba(103,232,249,.09)!important;box-shadow:inset 0 0 0 1px rgba(103,232,249,.35)!important'),
 ('Gold glass','background:rgba(245,184,46,.08)!important;box-shadow:inset 0 0 0 1px rgba(245,184,46,.38)!important'),
 ('Ink, gold top edge','background:#121a2b!important;box-shadow:inset 0 3px 0 #F5B82E!important'),
 # new
 ('NEW Row colour + gold rim','background:#18223a!important;box-shadow:inset 0 0 0 1px rgba(245,184,46,.45)!important'),
 ('NEW Row colour, lifted',G('#22304f','#18223a')),
 ('NEW Royal navy',G('#1d3270','#101a3c')),
 ('NEW Twilight',G('#2e2d5e','#171830')),
 ('NEW Deep wine',G('#3d1f30','#1f1019')),
 ('NEW Copper',G('#4a3021','#24170f')),
 ('NEW Charcoal, gold rim','background:#1a1d23!important;box-shadow:inset 0 0 0 1px rgba(245,184,46,.5)!important'),
 ('NEW Slate, cyan rim','background:#18223a!important;box-shadow:inset 0 0 0 1px rgba(103,232,249,.4)!important'),
 ('NEW Navy, gold corner glow','background:radial-gradient(120% 90% at 0% 0%,rgba(245,184,46,.22),transparent 55%),#16203a!important'),
 ('NEW Blue hour',G('#1f3a5f','#1a2140',150)),
 ('NEW Midnight + gold line','background:#141d33!important;box-shadow:inset 3px 0 0 #F5B82E!important'),
 ('NEW Smoked glass','background:rgba(24,34,58,.55)!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.22)!important;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)')]
ims=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#baskets',3000)
    pg.evaluate("()=>{const e=document.querySelector('#app section.bkall2');e.scrollIntoView({block:'center'})}");pg.wait_for_timeout(500)
    for k,(n,c) in enumerate(V):
        pg.evaluate("c=>{let s=document.getElementById('mkcol');if(!s){s=document.createElement('style');s.id='mkcol';document.head.appendChild(s)}s.textContent=c}",(S+'{'+c+'}') if c else '');pg.wait_for_timeout(200)
        el=pg.query_selector('#app .bkcol.bkc1');p=f'/tmp/ks/c24_{k}.png';el.screenshot(path=p);ims.append((f'{k} {n}' if k else n,p))
    ctx.close();b.close()
W1,H1=Image.open(ims[0][1]).size;W1//=2;H1//=2;cols=4;rows=(len(ims)+cols-1)//cols
S2=Image.new('RGB',(cols*(W1+20)+20,rows*(H1+44)+10),(250,250,250));d=ImageDraw.Draw(S2)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
for k,(n,p) in enumerate(ims):x=20+(k%cols)*(W1+20);y=10+(k//cols)*(H1+44);d.text((x,y+6),n,fill='black',font=F);S2.paste(Image.open(p).resize((W1,H1)),(x,y+32))
S2.save('mock.png');print(S2.size,len(ims))
