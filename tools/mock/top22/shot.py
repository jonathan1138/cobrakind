exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
D='html:not([data-theme=light]) body #app '
Z=':is(#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz,*)'
TOP=['a.wlrow','.thg a.thr','.blpg details.pcard>.pcb','.bkcol>.bkcb','.pflist>.pfr','.pflist>.pfrf','#band.mpband .hotb.mpb :is(.hrow,.lotr,.mprv1,.bkexc,.bkexa,.mpcard)','a.cat']
def top(c,edge='.07'):return '\n'.join(D+r+Z+'{background-color:'+c+'!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,'+edge+')!important}' for r in TOP)
V=[('1  Now: top #212d4a',''),('2  Top #273453',top('#273453','.08')),('3  Top #2c3a5c',top('#2c3a5c','.09')),('4  Top #313f62',top('#313f62','.10'))]
SC=[('Watchlist','#watchlist'),('Messages','#messages')]
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900)
    go(pg,'#search',2500);pg.fill('#srq','mario');pg.wait_for_timeout(1200);pg.evaluate("[...document.querySelectorAll('#srout .srstar')].slice(0,5).forEach(s=>s.click())");pg.wait_for_timeout(800)
    for si,(sn,h) in enumerate(SC):
        go(pg,h,2500);pg.evaluate("scrollTo(0,document.documentElement.scrollHeight)");pg.wait_for_timeout(800)
        for vi,(n,c) in enumerate(V):
            pg.evaluate("c=>{let s=document.getElementById('mkt');if(!s){s=document.createElement('style');s.id='mkt';document.head.appendChild(s)}s.textContent=c}",c);pg.wait_for_timeout(250)
            p=f'/tmp/ks/top_{si}_{vi}.png';pg.screenshot(path=p);shots.append((si,vi,n,p))
    ctx.close();b.close()
w,h=Image.open(shots[0][3]).size;W1,H1=w//2,h//2
S=Image.new('RGB',(4*(W1+20)+20,2*(H1+40)+10),(255,255,255));d=ImageDraw.Draw(S)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',14)
for si,vi,n,p in shots:
    x=20+vi*(W1+20);y=10+si*(H1+40);d.text((x,y+8),n,fill='black',font=F);S.paste(Image.open(p).resize((W1,H1)),(x,y+30))
S.save('tools/mock/top22/mock.png');print(S.size)
