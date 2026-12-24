exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw
D='tools/mock/dec23/lotlight/'
Z='#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz'
OPTS=[('1 Now: pale teal','#E0F1F3','#C4E1E6'),('2 Stronger teal','#C9E7EC','#9FD0D9'),('3 Seafoam','#DDF3EA','#BEE5D5'),
      ('4 Aqua mist','#E3F4F8','#CBE9F2'),('5 Teal + white','#FFFFFF','#D6EEF1'),('6 Cool slate','#E6ECF1','#CFD9E2')]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    tiles=[]
    for name,c1,c2 in OPTS:
        ctx,pg,errs=page(b,False,True,SEED+';'+IMG+W);pg.set_viewport_size({'width':1300,'height':760});pg.goto(BASE+'#basket-lt');pg.wait_for_timeout(2200)
        pg.add_style_tag(content=f"html body #app .pfw:not(.isall) .pfb:is({Z},section){{background-color:{c2}!important;background-image:linear-gradient(160deg,{c1},{c2})!important}}");pg.wait_for_timeout(200)
        r=pg.evaluate("(()=>{const r=document.querySelector('.pfb').getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
        p=D+'t%s.png'%name[0];pg.screenshot(path=p,clip={'x':r[0]-14,'y':r[1]-14,'width':r[2]+28,'height':r[3]+120});tiles.append((name,p));ctx.close()
    ims=[Image.open(p) for _,p in tiles];w,h=ims[0].size
    o=Image.new('RGB',(w*2+30,(h+30)*3+10),'#EDEEF1');d=ImageDraw.Draw(o)
    for i,(nm,_) in enumerate(tiles):
        x=10+(i%2)*(w+10);y=10+(i//2)*(h+30);d.text((x+4,y+6),nm,fill='black');o.paste(ims[i],(x,y+22))
    o.save(D+'light.png')
