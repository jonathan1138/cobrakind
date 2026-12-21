import time,json
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
now=int(time.time()*1000)
watch=[{'ref':r,'c':1,'e':0,'at':now-k*1000,'t':''} for k,r in enumerate(['pm:1062','pm:829','g:snes:1674','g:nes:334','pkmn:ex10-102'])]
WI="try{localStorage.setItem('ck-watch',%s)}catch(e){}"%json.dumps(json.dumps(watch))
Z=":is(#zz#zz#zz#zz#zz#zz,div,a)"
SEL="html body #app .pflist>.pfr{Z},html body #app .pflist>.pfr>.pfrf{Z},html body #app a.wlrow{Z},html body #app .thg a.thr{Z}"
V=[('Now: rows darker than sheet',None),('Lighter A #1c2741','#1c2741'),('Lighter B #202c48','#202c48')]
P=[('#basket-mystuff','.pflist'),('#watchlist','.wllist'),('#messages','.thg')]
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W+';'+WI);pg.goto(BASE+'#home');pg.wait_for_timeout(900)
    for h,anchor in P:
        go(pg,h,3000)
        if h=='#basket-mystuff':pg.evaluate("document.querySelector('.pflist').scrollIntoView({block:'start'})");pg.wait_for_timeout(300)
        for k,(n,c) in enumerate(V):
            css='' if c is None else SEL.replace('{Z}',Z)+"{background:"+c+"!important}"
            pg.evaluate("c=>{let s=document.getElementById('mkr');if(!s){s=document.createElement('style');s.id='mkr';document.head.appendChild(s)}s.textContent=c}",css);pg.wait_for_timeout(200)
            p=f'/tmp/ks/lay_{h[1:]}_{k}.png';pg.screenshot(path=p);shots.append((h,n,p))
    ctx.close();b.close()
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19)
W1,H1=390,844;cols=3;rows=3
S=Image.new('RGB',(cols*(W1+20)+20,rows*(H1+60)+10),(250,250,250));d=ImageDraw.Draw(S)
for k,(h,n,p) in enumerate(shots):x=20+(k%cols)*(W1+20);y=10+(k//cols)*(H1+60);d.text((x,y+8),n,fill='black',font=F);S.paste(Image.open(p).resize((W1,H1)),(x,y+45))
S.save('mock.png');print(S.size)
