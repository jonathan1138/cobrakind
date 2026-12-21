exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
CSS="html body #app .hban.bkhero:is(#zz#zz#zz#zz,div,section){background:transparent!important;border:0!important;box-shadow:none!important;outline:0!important}html body #app .hban.bkhero::before,html body #app .hban.bkhero::after{display:none!important}"
out=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for lt,t in ((False,'Dark'),(True,'Light')):
        ctx,pg,errs=page(b,True,lt,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#baskets',2500)
        p=f'/tmp/ks/hdm_{t}_0.png';pg.screenshot(path=p);out.append((t+': now',p))
        pg.add_style_tag(content=CSS);pg.wait_for_timeout(300);p=f'/tmp/ks/hdm_{t}_1.png';pg.screenshot(path=p);out.append((t+': no card behind the header',p))
        ctx.close()
    b.close()
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
S=Image.new('RGB',(4*410+10,900),(250,250,250));d=ImageDraw.Draw(S)
for k,(n,p) in enumerate(out):x=10+k*410;d.text((x,15),n,fill='black',font=F);S.paste(Image.open(p).resize((390,844)),(x,50))
S.save('/home/claude/cobrakind/tools/mock/hd21/mock.png')
