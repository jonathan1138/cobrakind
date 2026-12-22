import time,json
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
now=int(time.time()*1000)
watch=[{'ref':r,'c':1,'e':0,'at':now-k*1000,'t':''} for k,r in enumerate(['pm:1062','pm:829','g:snes:1674','g:nes:334','pkmn:ex10-102'])]
WI="try{localStorage.setItem('ck-watch',%s)}catch(e){}"%json.dumps(json.dumps(watch))
D="html:not([data-theme=light]) body #app "
Z=lambda t:f":is(#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz,{t})"
INK='#0e1524';ROW='#18223a'
def css(hdr,hline='rgba(255,255,255,.12)'):
    return (f"{D}section.pfh.pug{Z('section')},{D}section.pfh.mppin{Z('section')},{D}.wllist{Z('div')},{D}.pfscroll>.inbox{Z('div')}{{background:{INK}!important}}"
     f"{D}a.wlrow{Z('a')},{D}.thg a.thr{Z('a')},{D}.pflist>.pfr{Z('div')},{D}.pflist>.pfr>.pfrf{Z('div')}{{background:{ROW}!important}}"
     f"{D}.wlgh{Z('div')},{D}.thg>summary{Z('summary')}{{background:{hdr}!important;border-bottom:1px solid {hline}!important}}")
V=[('Now','#watchlist',''),
   ('A  Ink frame, rows #18223a, headers ink','#watchlist',css(INK)),
   ('B  …headers a shade up (#141d33)','#watchlist',css('#141d33')),
   ('C  …headers same as rows, stronger line','#watchlist',css(ROW,'rgba(255,255,255,.2)')),
   ('B on Messages','#messages',css('#141d33')),
   ('B on All my stuff','#basket-mystuff',css('#141d33'))]
out=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W+';'+WI);pg.goto(BASE+'#home');pg.wait_for_timeout(900)
    cur=None
    for k,(n,h,c) in enumerate(V):
        if h!=cur:go(pg,h,3000);cur=h
        pg.evaluate("c=>{let s=document.getElementById('mkr');if(!s){s=document.createElement('style');s.id='mkr';document.head.appendChild(s)}s.textContent=c}",c);pg.wait_for_timeout(250)
        if h=='#basket-mystuff':pg.evaluate("document.querySelector('.pflist').scrollIntoView({block:'start'})")
        else:pg.evaluate("()=>{const s=[...document.querySelectorAll('.pfh.pug')].pop();s&&s.scrollIntoView({block:'start'})}")
        pg.wait_for_timeout(300);p=f'/tmp/ks/ink{k}.png';pg.screenshot(path=p);out.append((n,p))
    print(errs);ctx.close();b.close()
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
W1,H1=390,844;cols=3;rows=2
S=Image.new('RGB',(cols*(W1+20)+20,rows*(H1+56)+10),(250,250,250));d=ImageDraw.Draw(S)
for k,(n,p) in enumerate(out):x=20+(k%cols)*(W1+20);y=10+(k//cols)*(H1+56);d.text((x,y+8),n,fill='black',font=F);S.paste(Image.open(p).resize((W1,H1)),(x,y+42))
S.save('mock.png');print(S.size)
