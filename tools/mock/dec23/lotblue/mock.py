exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw
D='tools/mock/dec23/lotblue/'
Z='#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz'
OPTS=[('1 Palette blue (our #a8d0f9 family)','#DCEBFD','#BBD7F8'),('2 Light sky','#EAF2FC','#CFE0F6'),('3 Periwinkle','#E8EBFA','#CCD5F3'),
      ('4 Ice blue','#F0F5FC','#D7E5F7'),('5 Cornflower','#DFEAFB','#B9CFF1'),('6 Blue-grey','#EAEFF5','#D0DBE8')]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,False,True,SEED+';'+IMG+W);pg.set_viewport_size({'width':1300,'height':760});pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(2300)
    r=pg.evaluate("(()=>{const r=document.querySelector('.pfb').getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
    pg.screenshot(path=D+'ref.png',clip={'x':r[0]-10,'y':r[1]-10,'width':r[2]+20,'height':r[3]+20});ctx.close()
    T=[]
    for nm,c1,c2 in OPTS:
        ctx,pg,errs=page(b,False,True,SEED+';'+IMG+W);pg.set_viewport_size({'width':1300,'height':760});pg.goto(BASE+'#basket-lt');pg.wait_for_timeout(2200)
        pg.add_style_tag(content=f"html body #app .pfw:not(.isall) .pfb:is({Z},section){{background:linear-gradient(160deg,{c1},{c2})!important}}\nhtml body #app .pfw:not(.isall) .pfb .pftr>.pfmore>summary:is({Z},summary),html body #app .pfw:not(.isall) .pfb .pfgear:is({Z},button),html body #app .pfw:not(.isall) .pfb .pfrg>button.on:is({Z},button){{background:rgba(30,80,160,.12)!important;color:#12305E!important}}");pg.wait_for_timeout(200)
        r=pg.evaluate("(()=>{const r=document.querySelector('.pfb').getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
        p=D+'t%s.png'%nm[0];pg.screenshot(path=p,clip={'x':r[0]-10,'y':r[1]-10,'width':r[2]+20,'height':r[3]+20});T.append((nm,p));ctx.close()
    ref=Image.open(D+'ref.png');ims=[Image.open(p) for _,p in T];w,h=ims[0].size
    W=max(w*2+30,ref.width+20);o=Image.new('RGB',(W,ref.height+40+(h+30)*3+10),'#EDEEF1');d=ImageDraw.Draw(o)
    d.text((14,8),'All my stuff (now, for reference)',fill='black');o.paste(ref,(10,26))
    y0=ref.height+40
    for i,(nm,_) in enumerate(T):
        x=10+(i%2)*(w+10);y=y0+(i//2)*(h+30);d.text((x+4,y+6),nm,fill='black');o.paste(ims[i],(x,y+22))
    o.save(D+'light.png')
