exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
P='#app .pfempty2>.pfei'
V=[('1  Basket in the circle',P+'{width:64px!important;height:64px!important}'+P+'>svg{width:46px!important;height:46px!important}'),
   ('2  Basket, larger, no circle',P+'{background:none!important;box-shadow:none!important;width:96px!important;height:96px!important;margin-bottom:2px!important}'+P+'>svg{width:96px!important;height:96px!important}'),
   ('3  Basket on a soft tile',P+'{border-radius:22px!important;width:92px!important;height:92px!important}'+P+'>svg{width:70px!important;height:70px!important}'),
   ('4  Big basket + solid Add button',P+'{background:none!important;box-shadow:none!important;width:120px!important;height:120px!important}'+P+'>svg{width:120px!important;height:120px!important}#app .pfempty2>.pfeadd{background:#4ADE80!important;color:#06210f!important;border-color:#4ADE80!important}')]
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#baskets',2500)
        bk=pg.evaluate("(document.querySelector('#app svg.ckbk')||{}).outerHTML")
        pg.evaluate("(document.querySelector('#app section.bkall2 a')||document.querySelector('#app section.bkall2 [href]')).click()");pg.wait_for_timeout(2500)
        pg.evaluate("h=>{document.querySelector('#app .pfempty2>.pfei').innerHTML=h.replace(/ckbk(\\d+)([ah])/g,'ckbkE$2')}",bk)
        for k,(n,c) in enumerate(V):
            pg.evaluate("c=>{let s=document.getElementById('mke');if(!s){s=document.createElement('style');s.id='mke';document.head.appendChild(s)}s.textContent=c}",c)
            pg.wait_for_timeout(200);p=f'/tmp/ks/e23_{int(light)}_{k}.png';pg.locator('#app .pflist').screenshot(path=p);shots.append((light,k,n,p))
        ctx.close()
    b.close()
H=max(Image.open(x[3]).size[1] for x in shots);w=Image.open(shots[0][3]).size[0];W1,H1=w//2,H//2
S=Image.new('RGB',(4*(W1+20)+20,2*(H1+40)+10),(255,255,255));d=ImageDraw.Draw(S)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
for light,k,n,p in shots:
    im=Image.open(p);x=20+k*(W1+20);y=10+int(light)*(H1+40);d.text((x,y+8),n,fill='black',font=F);S.paste(im.resize((im.size[0]//2,im.size[1]//2)),(x,y+30))
S.save('tools/mock/emp23/mock.png');print(S.size)
