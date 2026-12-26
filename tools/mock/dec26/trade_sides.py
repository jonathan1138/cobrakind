# Dec 26 11:51: You get / You give in the trade dialog, five subtle ways to tell them apart (mock on the real dialog, light and dark) -> /tmp/You get and you give.png
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
from PIL import Image,ImageDraw,ImageFont
Z='#zz'*70;S=f'html body #intm .trside:is({Z},section)'
T=lambda c,p:f'color-mix(in srgb,var({c}) {p}%,var(--n-s1))'
g,v='--x-want','--x-sell'
def both(f):return f('get',g)+f('give',v)
sel=lambda k:f'html body #intm .trside.{k}:is({Z},section)'
ar=lambda k,c,box:sel(k)+f' .trsh>b::before{{content:"{"↓" if k=="get" else "↑"}";{box}}}'
O=[('Now',''),
('1. Colored titles',both(lambda k,c:sel(k)+f' .trsh>b{{color:var({c})!important}}'+ar(k,c,'margin-right:6px'))),
('2. Tinted heading',both(lambda k,c:sel(k)+'{overflow:hidden}'+sel(k)+f' .trsh{{margin:-10px -12px 8px!important;padding:9px 12px!important;background:{T(c,10)}}}'+sel(k)+f' .trsh>b{{color:var({c})!important}}')),
('3. Colored edge',both(lambda k,c:sel(k)+f'{{border-left:4px solid var({c})!important}}'+sel(k)+f' .trsh>b{{color:var({c})!important}}')),
('4. Soft wash',both(lambda k,c:sel(k)+f'{{background:{T(c,7)}!important;border-color:{T(c,28)}!important}}'+sel(k)+f' .trsh>b{{color:var({c})!important}}'+sel(k)+' .trbtn{background:var(--n-s1)!important}')),
('5. Gray cards, round arrows',both(lambda k,c:sel(k)+'{background:var(--n-bg)!important}'+sel(k)+' .trbtn{background:var(--n-s1)!important}'+sel(k)+' .trsh{align-items:center!important}'+ar(k,c,f'display:inline-grid;place-items:center;width:20px;height:20px;margin-right:8px;border-radius:50%;background:var({c});color:var(--n-on);font-size:12px;vertical-align:1px')))]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
if __name__=='__main__':
  with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);R=[]
    ctx,pg,errs=page(br,True,True,INIT);pg.goto(BASE+'#g-nes-1141');pg.wait_for_timeout(3500)
    pg.evaluate("[...document.querySelectorAll('.hmob .hmc.a')].find(e=>e.offsetWidth&&!e.closest('[inert]')&&!e.classList.contains('dpme')).click()");pg.wait_for_timeout(1800)
    pg.evaluate("[...document.querySelectorAll('button')].find(e=>e.offsetWidth&&/^Offer to sell/.test(e.textContent.trim())).click()");pg.wait_for_timeout(1500)
    pg.evaluate("[...document.querySelectorAll('.kindsw button')].find(b=>/trade/i.test(b.textContent)).click()");pg.wait_for_timeout(2500)
    pg.add_style_tag(content='x{}');pg.evaluate("()=>{const s=document.createElement('style');s.id='mk';document.body.append(s)}")
    for m in('light','dark'):
        pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}",m)
        for n,c in O:
            pg.evaluate("c=>{document.getElementById('mk').textContent=c}",c);pg.wait_for_timeout(250)
            b=pg.evaluate("()=>{const a=document.querySelector('.trside.get').getBoundingClientRect(),b=document.querySelector('.trside.give').getBoundingClientRect();return [a.top-10,b.bottom+10]}")
            pg.screenshot(path='/tmp/q.png',clip={'x':0,'y':b[0],'width':390,'height':b[1]-b[0]});R.append((m,n,Image.open('/tmp/q.png').convert('RGB')))
    h=max(r[2].height for r in R)+56;o=Image.new('RGB',(2*800+20,6*h+20),'#C9CFD9');d=ImageDraw.Draw(o)
    for k,(m,n,i) in enumerate(R):
        x=10+(k//6)*800;y=10+(k%6)*h;d.rectangle([x,y,x+780,y+h-10],fill='#FFFFFF' if m=='light' else '#1C2538');d.text((x+44,y+12),n,font=f,fill='#0E1524' if m=='light' else '#E7E9EE');o.paste(i,(x,y+48))
    o.save('/tmp/You get and you give.png');print(o.size)
