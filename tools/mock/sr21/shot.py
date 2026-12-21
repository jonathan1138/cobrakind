exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
Z=":is(#zz#zz#zz#zz#zz,div)"
V=[('Now #18223a',None),('Down 1 #161f36','#161f36'),('Down 2 #141d33 (navy rows)','#141d33'),('Down 3 #121a2e','#121a2e'),
   ('Up 1 #1b2640','#1b2640'),('Up 2 #1e2a46','#1e2a46'),('Up 3 #222f4d','#222f4d')]
out=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#search',4000)
    for k,(n,c) in enumerate(V):
        css='' if c is None else f"html body #app .srres{Z},html body #app .srlist{Z}{{background:{c}!important}}"
        pg.evaluate("c=>{let s=document.getElementById('mkr');if(!s){s=document.createElement('style');s.id='mkr';document.head.appendChild(s)}s.textContent=c}",css);pg.wait_for_timeout(200)
        p=f'/tmp/ks/sr_{k}.png';pg.screenshot(path=p);out.append((n,p))
    ctx.close();b.close()
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19)
W1,H1=390,844;cols=4;rows=2
S=Image.new('RGB',(cols*(W1+20)+20,rows*(H1+60)+10),(250,250,250));d=ImageDraw.Draw(S)
for k,(n,p) in enumerate(out):x=20+(k%cols)*(W1+20);y=10+(k//cols)*(H1+60);d.text((x,y+8),n,fill='black',font=F);S.paste(Image.open(p).resize((W1,H1)),(x,y+45))
S.save('mock.png');print(S.size)
