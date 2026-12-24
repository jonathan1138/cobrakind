exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw
D='tools/mock/dec23/postdark/'
Z='#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz'
GW='248,196,70';GS='103,232,249'
def bg(c,a,r,b1,b2,ang=200): return f"radial-gradient({r} at 100% 0%,rgba({c},{a}),transparent 62%),linear-gradient({ang}deg,{b1},{b2})"
OPTS=[('A Navy, glow upper right only','.42','120% 150%','#22305A','#0F162C'),('B Lighter navy at the glow, ink at lower left','.42','120% 150%','#26375F','#0A0F20'),
      ('C Deeper ink at lower left','.45','120% 150%','#1E2B52','#080C1A'),('D Deeper ink, stronger glow','.55','120% 150%','#1E2B52','#080C1A'),
      ('E Ink all over, glow only','.48','120% 150%','#121A33','#0A0F20'),('F Wider glow into ink','.42','150% 190%','#22305A','#090D1C')]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,False,False,SEED+';'+IMG+W);pg.set_viewport_size({'width':1300,'height':800})
    pg.goto(BASE+'#g-n64-413');pg.wait_for_timeout(3000);pg.click('.dpb .dpc.a:not(.dpme)');pg.wait_for_timeout(2500);uw=pg.url
    pg.goto(BASE+'#g-n64-413');pg.wait_for_timeout(3000);pg.click('.dpb .dpc.b:not(.dpme)');pg.wait_for_timeout(2500);us=pg.url
    rows=[]
    for nm,a,r,b1,b2 in OPTS:
        pair=[]
        for u,c,sel in ((uw,GW,'.ppg.want'),(us,GS,'.ppg:not(.want)')):
            pg.goto(u);pg.wait_for_timeout(1800)
            pg.add_style_tag(content=f"html body #app .ppw {sel} .pphead.pphero:is({Z},div){{background:{bg(c,a,r,b1,b2)}!important}}");pg.wait_for_timeout(200)
            rr=pg.evaluate("(()=>{const r=document.querySelector('.pphead').getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
            p=D+f'{nm[0]}{c[0]}.png';pg.screenshot(path=p,clip={'x':rr[0]-8,'y':rr[1]-8,'width':rr[2]+16,'height':rr[3]+16});pair.append(p)
        rows.append((nm,pair))
    ims=[[Image.open(p) for p in pr] for _,pr in rows];w=max(i.width for r in ims for i in r);h=max(i.height for r in ims for i in r)
    for part in (0,1):
        sub=rows[part*3:(part+1)*3];o=Image.new('RGB',(w*2+30,(h+30)*3+10),'#0B1020');d=ImageDraw.Draw(o)
        for j,(nm,pr) in enumerate(sub):
            y=10+j*(h+30);d.text((14,y+6),nm,fill='white')
            for k,p in enumerate(pr):o.paste(Image.open(p),(10+k*(w+10),y+22))
        o.save(D+'options%d.png'%(part+1))
