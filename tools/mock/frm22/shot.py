exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
D='html:not([data-theme=light]) body #app '
Z=':is(#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz,*)'
ROWS=['a.wlrow','.thg a.thr','.blpg details.pcard>.pcb','.bkcol>.bkcb','.pflist>.pfr','.pflist>.pfrf','.hotb.mpb :is(.hrow,.lotr,.mprv1,.bkexc,.bkexa)','section.bkall2']
def rows(decl,skip_all=True):return '\n'.join(D+r+Z+'{'+decl+'}' for r in ROWS if not(skip_all and r=='section.bkall2'))
V=[('1  Now: frame #131c30, cards #18223a',''),
   ('2  Cards one step lighter #1d2843',rows('background:#1d2843!important')),
   ('3  Cards #18223a + a thin light edge',rows('box-shadow:inset 0 0 0 1px rgba(255,255,255,.09)!important')),
   ('4  Cards lighter #1d2843 + thin edge',rows('background:#1d2843!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.07)!important'))]
SC=[('Baskets','#baskets'),('Market','#games'),('Messages','#messages')]
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900)
    for si,(sn,h) in enumerate(SC):
        go(pg,h,3000)
        if h=='#games':pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})");pg.wait_for_timeout(1200)
        if h=='#baskets':pg.evaluate("scrollTo(0,document.documentElement.scrollHeight)");pg.wait_for_timeout(900)
        for vi,(n,c) in enumerate(V):
            pg.evaluate("c=>{let s=document.getElementById('mkf');if(!s){s=document.createElement('style');s.id='mkf';document.head.appendChild(s)}s.textContent=c}",c);pg.wait_for_timeout(250)
            p=f'/tmp/ks/frm_{si}_{vi}.png';pg.screenshot(path=p);shots.append((si,vi,n,sn,p))
    ctx.close();b.close()
w,h=Image.open(shots[0][4]).size;W1,H1=w//2,h//2
S=Image.new('RGB',(4*(W1+20)+20,3*(H1+40)+10),(255,255,255));d=ImageDraw.Draw(S)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
for si,vi,n,sn,p in shots:
    x=20+vi*(W1+20);y=10+si*(H1+40);d.text((x,y+8),n,fill='black',font=F);S.paste(Image.open(p).resize((W1,H1)),(x,y+30))
S.save('tools/mock/frm22/mock.png');print(S.size)
