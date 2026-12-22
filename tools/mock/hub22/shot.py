exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
CSS='''#app .mksheet{position:relative;margin:6px 8px 0;border-radius:24px 24px 0 0;background:#131c30;box-shadow:inset 0 0 0 1px rgba(255,255,255,.10);padding:22px 0 0}
#app .mksheet::before{content:"";position:absolute;top:8px;left:50%;width:36px;height:4px;margin-left:-18px;border-radius:2px;background:rgba(255,255,255,.28)}
#app .mksheet>.w{padding-left:6px!important;padding-right:6px!important}
#app .mksheet.pin{position:fixed;left:0;right:0;margin:0;top:var(--hb);bottom:var(--tb);overflow:auto;border-radius:0;box-shadow:inset 0 1px 0 rgba(255,255,255,.10);z-index:5}
html[data-theme=light] #app .mksheet{background:rgb(10,10,12)}'''
WRAP='''([from,pin])=>{const s=document.createElement('style');s.textContent=window.__CSS;document.head.appendChild(s);const app=document.querySelector('#app');const kids=[...app.children].slice(from);const w=document.createElement('div');w.className='mksheet';app.insertBefore(w,kids[0]);kids.forEach(k=>w.appendChild(k));
 const hb=document.querySelector('body>header').getBoundingClientRect().bottom,tb=document.getElementById('tabbar');const t=tb?innerHeight-tb.getBoundingClientRect().top:0;document.documentElement.style.setProperty('--hb',hb+'px');document.documentElement.style.setProperty('--tb',t+'px');
 if(pin){w.classList.add('pin');w.scrollTop=pin}}'''
V=[('Now',None,0),('A  Tabs + list in the card',1,0),('A  pinned, list scrolling inside',1,420),('B  List only in the card',3,0),('B  pinned',3,300)]
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        for k,(n,frm,pin) in enumerate(V):
            if light and k not in (1,2):continue
            ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(2200)
            if frm is not None:pg.evaluate("c=>{window.__CSS=c}",CSS);pg.evaluate(WRAP,[frm,pin]);pg.wait_for_timeout(400)
            p=f'/tmp/ks/hub_{int(light)}_{k}.png';pg.screenshot(path=p);shots.append(((' light: ' if light else '')+n,p));ctx.close()
    b.close()
w,h=Image.open(shots[0][1]).size;W1,H1=w//2,h//2;c=4;r=(len(shots)+c-1)//c
S=Image.new('RGB',(c*(W1+20)+20,r*(H1+40)+10),(255,255,255));d=ImageDraw.Draw(S)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
for i,(n,p) in enumerate(shots):
    x=20+(i%c)*(W1+20);y=10+(i//c)*(H1+40);d.text((x,y+8),f'{i+1}  {n.strip()}',fill='black',font=F);S.paste(Image.open(p).resize((W1,H1)),(x,y+30))
S.save('tools/mock/hub22/mock.png');print(S.size)
