import sys;sys.path.insert(0,'tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
src=open('tools/check/chat/flow_shots.py').read();i=src.find('SEED=r"""');j=src.find('"""',i+9);exec(src[i:j+3])
F='html body #app .flow:is(#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz,section)'
Q=lambda sel,decl:F+' '+sel+'{'+decl+'}'
quiet_lines=Q('.ngmid>i','background:rgba(255,255,255,.18)!important;-webkit-mask:none!important;mask:none!important')
calm_text=Q('.fls .flsx','color:var(--mist)!important')
V=[('1  Now',''),
 ('2  Quiet: gold dot only',
  Q('.flpr>i','background:rgba(255,255,255,.12)!important')+Q('.flpr>i.done','background:rgba(255,255,255,.55)!important')+Q('.flpr>i.now','background:#fff!important')+
  Q('.flr1>b','color:var(--mist)!important')+Q('.ngstrip b','color:var(--bone)!important')+quiet_lines+calm_text),
 ('3  Gold accent only',
  Q('.flpr>i','background:rgba(255,255,255,.12)!important')+Q('.flpr>i.done','background:rgba(245,184,46,.45)!important')+Q('.flpr>i.now','background:#F5B82E!important')+
  Q('.ngstrip .b>b','color:var(--bone)!important')+quiet_lines+calm_text),
 ('4  Calm + white button',
  Q('.flpr>i','background:rgba(255,255,255,.12)!important')+Q('.flpr>i.done','background:rgba(255,255,255,.5)!important')+Q('.flpr>i.now','background:#F5B82E!important')+
  Q('.flr1>b','color:var(--mist)!important')+quiet_lines+calm_text+Q('.fb.ok','background:#fff!important;color:#0b0a08!important'))]
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED);pg.goto(BASE+'#messages-102');pg.wait_for_timeout(3000)
    for vi,(n,c) in enumerate(V):
        pg.evaluate("c=>{let s=document.getElementById('mkfl');if(!s){s=document.createElement('style');s.id='mkfl';document.head.appendChild(s)}s.textContent=c}",c);pg.wait_for_timeout(250)
        p=f'/tmp/ks/fl_{vi}.png';pg.locator('#app section.flow').screenshot(path=p);shots.append((vi,n,p))
    ctx.close();b.close()
w,h=Image.open(shots[0][2]).size
S=Image.new('RGB',(2*(w+30)+30,2*(h+50)+10),(255,255,255));d=ImageDraw.Draw(S)
FN=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
for vi,n,p in shots:
    x=30+(vi%2)*(w+30);y=10+(vi//2)*(h+50);d.text((x,y+10),n,fill='black',font=FN);S.paste(Image.open(p),(x,y+44))
S.save('tools/mock/flow22/mock.png');print(S.size)
