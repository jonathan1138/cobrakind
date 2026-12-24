exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw
D='tools/mock/dec23/wantdark/'
Z='#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz'
NAVY='linear-gradient(160deg,#21305A,#111930)'
OPTS=[('1 Built',None),('2 Option 2',f'radial-gradient(120% 150% at 100% 0%,rgba(245,184,46,.62),transparent 62%),{NAVY}'),('8 Option 8','radial-gradient(120% 150% at 100% 0%,rgba(250,204,92,.34),transparent 60%),linear-gradient(160deg,#18223F,#0C1226)')]
OLD=[('1 Now: navy, gold glow top right',None),
 ('2 Stronger gold, top right',f'radial-gradient(120% 150% at 100% 0%,rgba(245,184,46,.62),transparent 62%),{NAVY}'),
 ('3 Gold from the left (mirror of sells)',f'radial-gradient(120% 150% at 0% 0%,rgba(245,184,46,.50),transparent 62%),{NAVY}'),
 ('4 Gold glow, bottom right',f'radial-gradient(110% 140% at 100% 100%,rgba(245,184,46,.50),transparent 62%),{NAVY}'),
 ('5 Gold both corners',f'radial-gradient(90% 120% at 100% 0%,rgba(245,184,46,.45),transparent 60%),radial-gradient(90% 120% at 0% 100%,rgba(245,184,46,.28),transparent 60%),{NAVY}'),
 ('6 Navy into bronze, diagonal','linear-gradient(135deg,#1C2748 0%,#22305A 40%,#5C4519 100%)'),
 ('7 Gold band across the top',f'linear-gradient(180deg,rgba(245,184,46,.30),transparent 55%),{NAVY}'),
 ('8 Midnight, soft honey','radial-gradient(120% 150% at 100% 0%,rgba(250,204,92,.34),transparent 60%),linear-gradient(160deg,#18223F,#0C1226)'),
 ('9 Navy, amber glow',f'radial-gradient(120% 150% at 100% 0%,rgba(245,140,30,.45),transparent 62%),{NAVY}'),
 ('10 Indigo navy, gold glow','radial-gradient(120% 150% at 100% 0%,rgba(245,184,46,.48),transparent 62%),linear-gradient(160deg,#2A2C5E,#141533)'),
 ('11 Navy, gold sweep from the right',f'linear-gradient(90deg,transparent 30%,rgba(245,184,46,.38) 100%),{NAVY}'),
 ('12 Teal-navy, gold glow','radial-gradient(120% 150% at 100% 0%,rgba(245,184,46,.50),transparent 62%),linear-gradient(160deg,#1C3550,#0E1B2C)')]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,False,False,SEED+';'+IMG+W);pg.set_viewport_size({'width':1300,'height':800});pg.goto(BASE+'#g-n64-413');pg.wait_for_timeout(3000)
    pg.click('.dpb .dpc.a:not(.dpme)');pg.wait_for_timeout(2500)
    P=[]
    for nm,bg in OPTS:
        pg.evaluate("document.getElementById('mkst')&&document.getElementById('mkst').remove()")
        if bg:pg.evaluate("c=>{const s=document.createElement('style');s.id='mkst';s.textContent=c;document.head.appendChild(s)}",f"html body #app .ppw .ppg.want .pphead.pphero:is({Z},div){{background:{bg}!important}}")
        pg.wait_for_timeout(200);r=pg.evaluate("(()=>{const r=document.querySelector('.pphead').getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
        p=D+'o%02d.png'%int(nm.split()[0]);pg.screenshot(path=p,clip={'x':r[0]-8,'y':r[1]-8,'width':r[2]+16,'height':r[3]+16});P.append((nm,p))
    ims=[Image.open(p) for _,p in P];w,h=ims[0].size
    for part in (0,):
        sub=list(enumerate(P))[part*6:(part+1)*6]
        o=Image.new('RGB',(w*3+40,(h+30)+10),'#0B1020');d=ImageDraw.Draw(o)
        for j,(i,(nm,_)) in enumerate(sub):
            x=10+j*(w+10);y=10;d.text((x+4,y+6),nm,fill='white');o.paste(ims[i],(x,y+22))
        o.save(D+'built.png')
