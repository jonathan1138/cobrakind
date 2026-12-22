exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
small=open('brand/simple/mark-for-dark-backgrounds.svg').read()
small=small[small.find('<svg'):].replace('<svg','<svg width="34" height="34"',1)
V=[('1  Cobra mark (the header one)',"(()=>{const m=document.querySelector('#hamb svg.ckmark').cloneNode(true);m.setAttribute('width','38');m.setAttribute('height','38');return m.outerHTML})()",''),
   ('2  Cobra mark, no circle',"(()=>{const m=document.querySelector('#hamb svg.ckmark').cloneNode(true);m.setAttribute('width','52');m.setAttribute('height','52');return m.outerHTML})()",'#app .pfempty2>.pfei{background:none!important;box-shadow:none!important;width:60px!important;height:60px!important}'),
   ('3  Small board mark (tab icon)',repr(small),''),
   ('4  Cobra mark, quiet (grey)',"(()=>{const m=document.querySelector('#hamb svg.ckmark').cloneNode(true);m.setAttribute('width','38');m.setAttribute('height','38');return m.outerHTML})()",'#app .pfempty2>.pfei svg{filter:grayscale(1) opacity(.75)}')]
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#baskets',2500)
        pg.evaluate("(document.querySelector('#app section.bkall2 a')||document.querySelector('#app section.bkall2 [href]')).click()");pg.wait_for_timeout(2500)
        for k,(n,js,c) in enumerate(V):
            pg.evaluate("([h,c])=>{document.querySelector('#app .pfempty2>.pfei').innerHTML=h;let s=document.getElementById('mke');if(!s){s=document.createElement('style');s.id='mke';document.head.appendChild(s)}s.textContent=c}",[pg.evaluate(js) if js.startswith('(') else eval(js),c])
            pg.wait_for_timeout(200);p=f'/tmp/ks/e22_{int(light)}_{k}.png';pg.locator('#app .pflist').screenshot(path=p);shots.append((light,k,n,p))
        ctx.close()
    b.close()
w,h=Image.open(shots[0][3]).size;W1,H1=w//2,h//2
S=Image.new('RGB',(4*(W1+20)+20,2*(H1+40)+10),(255,255,255));d=ImageDraw.Draw(S)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
for light,k,n,p in shots:
    x=20+k*(W1+20);y=10+int(light)*(H1+40);d.text((x,y+8),n,fill='black',font=F);S.paste(Image.open(p).resize((W1,H1)),(x,y+30))
S.save('tools/mock/emp22/mock.png');print(S.size)
