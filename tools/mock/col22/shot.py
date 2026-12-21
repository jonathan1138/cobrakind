exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
SEL={'#baskets':'#app section.bkall2','#basket-mystuff':'#app .pfw.isall>section.pfb'}
out=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for r,sel in SEL.items():
        shots={}
        for lt in (False,True):
            ctx,pg,errs=page(b,True,lt,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,r,2500)
            if r=='#baskets':pg.evaluate("()=>{if(window.pfTabTap)pfTabTap()}");pg.wait_for_timeout(900)
            box=pg.evaluate("s=>{const e=document.querySelector(s);const b=e.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom]}",sel)
            p=f'/tmp/ks/c22_{r[1:]}_{int(lt)}.png';pg.screenshot(path=p);shots[lt]=(p,box);ctx.close()
        dark=Image.open(shots[False][0]).convert('RGB');light=Image.open(shots[True][0]).convert('RGB')
        L,T,R,B=[int(round(v*2)) for v in shots[True][1]]
        # same card from light mode, cut on its rounded corners
        card=light.crop((L,T,R,B));m=Image.new('L',card.size,0);ImageDraw.Draw(m).rounded_rectangle([0,0,card.size[0]-1,card.size[1]-1],radius=36,fill=255)
        mix=dark.copy();Ld,Td=[int(round(v*2)) for v in shots[False][1][:2]];mix.paste(card,(Ld,Td),m)
        p=f'/tmp/ks/c22_{r[1:]}_mix.png';mix.save(p);out+= [(r[1:]+': dark now',shots[False][0]),(r[1:]+': dark, light-mode card',p)]
    b.close()
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
S=Image.new('RGB',(4*410+10,900),(250,250,250));d=ImageDraw.Draw(S)
for k,(n,p) in enumerate(out):x=10+k*410;d.text((x,18),n,fill='black',font=F);S.paste(Image.open(p).resize((390,844)),(x,50))
S.save('/home/claude/cobrakind/tools/mock/col22/mock.png')
