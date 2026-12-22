exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
Z=':is(#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz,*)'
def css(sheet,card,edge,shadow):
    L='html[data-theme=light] body #app'
    return f'''{L} .hotb.mpb{Z}{{background:{sheet}!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.10)!important}}
{L} .hotb.mpb>.bdock::before{Z}{{background:{sheet}!important}}
{L} .hotb.mpb .mppanel.mp-st .mpvt{Z}{{background:{sheet}!important}}
{L} .hotb.mpb :is(.hrow,.lotr,.mprv1,.bkexc,.mprvb2,.mpstat,.mptile){Z}{{background:{card}!important;border-color:{edge}!important;box-shadow:{shadow}!important}}
{L} .hotb.mpb .bdock .bjoin,{L} .hotb.mpb .bdock>a,{L} .hotb.mpb .bdock>button{Z}{{background:{card}!important}}'''
V=[('Now',None),
   ('A  App grey, white cards',css('var(--bgx)','#000','transparent','none')),
   ('B  App grey, white cards + hairline',css('var(--bgx)','#000','rgba(255,255,255,.12)','none')),
   ('C  App grey, white cards + soft shadow',css('var(--bgx)','#000','transparent','0 1px 3px rgba(255,255,255,.10),0 4px 12px rgba(255,255,255,.06)'))]
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#games',4000)
    bg=pg.evaluate("getComputedStyle(document.body).backgroundColor");print('body bg',bg)
    pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})");pg.wait_for_timeout(1200)
    for tab in ['Recent','Trends','Lots']:
        pg.evaluate("t=>[...document.querySelectorAll('.mptabs .pill')].find(x=>x.textContent.trim()===t).click()",tab);pg.wait_for_timeout(1500)
        for k,(n,c) in enumerate(V):
            pg.evaluate("c=>{let s=document.getElementById('mklm');if(!s){s=document.createElement('style');s.id='mklm';document.head.appendChild(s)}s.textContent=c}",(c or '').replace('var(--bgx)',bg));pg.wait_for_timeout(300)
            p=f'/tmp/ks/lm_{tab}_{k}.png';pg.screenshot(path=p);shots.append((tab,k,n,p))
    ctx.close();b.close()
w,h=Image.open(shots[0][3]).size;W1,H1=w//2,h//2
S=Image.new('RGB',(4*(W1+20)+20,3*(H1+40)+10),(255,255,255));d=ImageDraw.Draw(S)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
for i,(tab,k,n,p) in enumerate(shots):
    r=i//4;x=20+k*(W1+20);y=10+r*(H1+40);d.text((x,y+6),f'{n} — {tab}',fill='black',font=F);S.paste(Image.open(p).resize((W1,H1)),(x,y+30))
S.save('mock.png');print(S.size)
