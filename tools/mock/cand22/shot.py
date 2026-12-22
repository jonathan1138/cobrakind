import re
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
m=open('/tmp/ckmark.svg').read()
body=re.search(r'<path d="[^"]{10000,}" fill="var\(--lgsn\)"/>',m).group(0)
MK=m.replace(body,'').replace('class="ckmark"','class="ckmk"')
MK=re.sub(r'id="(ckl[a-z]+)"',r'id="\1-m"',MK);MK=re.sub(r'url\(#(ckl[a-z]+)\)',r'url(#\1-m)',MK)
CIRC='<span class="ckci" aria-hidden="true">'+MK+'</span>'
CSS='.ckci{display:grid;place-items:center;width:64px;height:64px;border-radius:50%;margin:0 auto 10px;background:color-mix(in srgb,var(--bone) 7%,transparent);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--bone) 12%,transparent)}.ckci>svg{width:44px;height:44px;display:block}'
def ins(sel,how):return "([h,c])=>{const s=document.createElement('style');s.textContent=c;document.head.appendChild(s);const e=document.querySelector('%s');if(!e)return false;%s;return true}"%(sel,how)
C=[('Empty market (Trends)','#games'),('Empty watchlist','#watchlist'),('Search, no results','#search'),('Page did not load','err')]
def prep(pg,ctx,k):
    if k=='#games':
        go(pg,'#games',3500);pg.evaluate("document.querySelector('[data-mpempty]').click()");pg.wait_for_timeout(2500)
        pg.evaluate("document.querySelector('.mptabs').scrollIntoView({block:'start'})");pg.wait_for_timeout(800)
        return ['#app .mpempty .mpei',"e.outerHTML=h"]
    if k=='#watchlist':go(pg,'#watchlist',2500);return ['#app .wlstart>.wlhead',"e.insertAdjacentHTML('beforebegin',h)"]
    if k=='#search':
        go(pg,'#search',2500);i=pg.query_selector('#app input[type=search],#app input');i.fill('zzqxv kkq');pg.keyboard.press('Enter');pg.wait_for_timeout(1500)
        return ['#app p.empty',"e.insertAdjacentHTML('beforebegin',h)"]
    if k=='err':
        ctx.route('**/data/**',lambda r:r.abort());go(pg,'#games',3000);return ['#app p.empty',"e.insertAdjacentHTML('beforebegin',h)"]
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for row,(light,after) in enumerate([(False,False),(False,True),(True,True)]):
        for ci,(n,k) in enumerate(C):
            ctx,pg,errs=page(b,True,light,SEED+';'+IMG);pg.goto(BASE+'#home');pg.wait_for_timeout(900)
            sel,how=prep(pg,ctx,k)
            if after:print(n,pg.evaluate(ins(sel,how),[CIRC,CSS]))
            pg.wait_for_timeout(300)
            e=pg.query_selector(sel.replace('>.wlhead','').replace(' .mpei','') if not after else ('#app .ckci'))
            if e:
                pg.evaluate("e=>e.scrollIntoView({block:'center'})",e);pg.wait_for_timeout(300)
            p=f'/tmp/ks/c22_{row}_{ci}.png';pg.screenshot(path=p);shots.append((row,ci,n,p));ctx.close()
    b.close()
w,h=Image.open(shots[0][3]).size;W1,H1=w//2,h//2
S=Image.new('RGB',(4*(W1+20)+20,3*(H1+40)+10),(255,255,255));d=ImageDraw.Draw(S)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
lab=['now','with the mark','with the mark (light)']
for row,ci,n,p in shots:
    x=20+ci*(W1+20);y=10+row*(H1+40);d.text((x,y+8),f'{n} — {lab[row]}',fill='black',font=F);S.paste(Image.open(p).resize((W1,H1)),(x,y+30))
S.save('tools/mock/cand22/mock.png');print(S.size)
