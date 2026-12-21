exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
Z=":is(#zz#zz#zz#zz#zz,div)"
R=f"html body #app .pflist>.pfr{Z},html body #app .pflist>.pfr>.pfrf{Z}"
V=[('1 Now (grey)',None),('2 Sheet colour (like Watchlist)','transparent'),('3 Deep navy','#141d33'),('4 Teal tint','#13323a'),
 ('5 Teal-grey','#1c2f35'),('6 Slate','#2a3343'),('7 Graphite','#23262d'),('8 Ink','#0f1626'),
 ('9 Steel blue','#22344a'),('10 Ocean','#102a45'),('11 Charcoal','#1a1d23'),('12 Frosted','rgba(255,255,255,.045)')]
out=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#basket-mystuff',2800)
    for k,(n,c) in enumerate(V):
        css='' if c is None else R+"{background:"+c+"!important}"
        pg.evaluate("c=>{let s=document.getElementById('mkr');if(!s){s=document.createElement('style');s.id='mkr';document.head.appendChild(s)}s.textContent=c}",css);pg.wait_for_timeout(200)
        p=f'/tmp/ks/hr_{k}.png';pg.screenshot(path=p);out.append((n,p))
    ctx.close();b.close()
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19)
W1,H1=390,844;cols=4;rows=3
S=Image.new('RGB',(cols*(W1+20)+20,rows*(H1+60)+10),(250,250,250));d=ImageDraw.Draw(S)
for k,(n,p) in enumerate(out):x=20+(k%cols)*(W1+20);y=10+(k//cols)*(H1+60);d.text((x,y+8),n,fill='black',font=F);S.paste(Image.open(p).resize((W1,H1)),(x,y+45))
S.save('/home/claude/cobrakind/tools/mock/hr21/mock.png');print(S.size)
