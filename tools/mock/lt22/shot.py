exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
L='html[data-theme=light] body #app '
Z=':is(#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz,*)'
SHEETS=['section.pfh.pug','.pfw>section.pfh','.wllist','.pfscroll>.inbox','.bkcol','.hotb.mpb','.hotb.mpb .mppanel.mp-st>.mpvw','.hotb.mpb>.bdock::before']
ROWS=['a.wlrow','.thg a.thr','.blpg details.pcard>.pcb','.bkcol>.bkcb','.pflist>.pfr','.pflist>.pfrf','.hotb.mpb :is(.hrow,.lotr,.mprv1,.bkexc,.mprvb2,.mpstat,.mptile,.bkexa)']
def css(sheet,shadow,edge):
    out=[L+s+Z+'{background:'+sheet+'!important}' for s in SHEETS]
    out.append(L+'.hotb.mpb.mppin>.mppanel.mp-st>.mpvw'+Z+'{box-shadow:0 -30px 0 12px '+sheet+'!important}')
    if shadow or edge:out+=[L+r+Z+'{box-shadow:'+(shadow or 'none')+'!important;border-color:'+(edge or 'transparent')+'!important}' for r in ROWS]
    return '\n'.join(out)
V=[('1  Before (white everywhere)','before',''),
   ('2  Now (grey card, white rows)','now',''),
   ('3  Softer grey card, white rows','now',css('rgb(10,10,12)',None,None)),
   ('4  Grey card, white rows + soft shadow','now',css('rgb(18,19,22)','0 1px 2px rgba(255,255,255,.10),0 3px 10px rgba(255,255,255,.07)','transparent'))]
SC=[('Trends','#games'),('Messages','#messages'),('Holdings','stuff')]
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for vi,(name,src,c) in enumerate(V):
        ctx,pg,errs=page(b,True,True,SEED+';'+IMG+W);pg.goto(BASE.replace('index.html','_before.html' if src=='before' else 'index.html')+'#home');pg.wait_for_timeout(900)
        if c:pg.add_init_script("") ;pg.add_style_tag(content=c)
        for sn,h in SC:
            if h=='stuff':go(pg,'#baskets',2500);pg.evaluate("(document.querySelector('#app section.bkall2 a')||document.querySelector('#app section.bkall2 [href]')).click()");pg.wait_for_timeout(2500);pg.evaluate("(()=>{const e=document.querySelector('#app .pfw>section.pfh');if(e)e.scrollIntoView({block:'start'})})()")
            else:
                go(pg,h,3000)
                if h=='#games':
                    pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})")
                    if src=='before':pg.evaluate("[...document.querySelectorAll('.mptabs .pill')].find(x=>x.textContent.trim()==='Trends').click()")
                    pg.wait_for_timeout(1500)
            if c and not pg.query_selector('style#mk'):pg.add_style_tag(content=c)
            pg.wait_for_timeout(700);p=f'/tmp/ks/lt22_{vi}_{sn}.png';pg.screenshot(path=p);shots.append((vi,sn,name,p))
        ctx.close()
    b.close()
w,h=Image.open(shots[0][3]).size;W1,H1=w//2,h//2
S=Image.new('RGB',(4*(W1+20)+20,3*(H1+40)+10),(255,255,255));d=ImageDraw.Draw(S)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',14)
for vi,sn,name,p in shots:
    si=[x[0] for x in SC].index(sn);x=20+vi*(W1+20);y=10+si*(H1+40);d.text((x,y+8),name,fill='black',font=F);S.paste(Image.open(p).resize((W1,H1)),(x,y+32))
S.save('mock.png');print(S.size)
