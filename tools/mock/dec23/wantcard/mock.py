exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw
D='tools/mock/dec23/wantcard/'
Z='#zz#zz#zz#zz#zz#zz#zz#zz#zz'
OPTS=[('A Back to before','linear-gradient(0deg,color-mix(in srgb,#B36900 16%,#16181d),color-mix(in srgb,#B36900 16%,#16181d))'),
 ('B Gold bar from the right, like a board row','linear-gradient(90deg,#18213A 0%,#18213A 35%,#4A3B1A 100%)'),
 ('C Gold corner fading into navy','linear-gradient(135deg,#5A4518 0%,#2A2A33 38%,#16203A 70%)'),
 ('D Like the Wants header: gold top-left, navy below','radial-gradient(70% 90% at 0% 0%,rgba(245,184,46,.30),transparent 70%),linear-gradient(180deg,#1B2440,#131A2E)'),
 ('E Navy with a gold edge line','linear-gradient(160deg,#1E2A4A,#121A30)'),
 ('F Warm graphite','linear-gradient(160deg,#3A3326,#1E1B16)')]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,False,False,SEED+';'+IMG+W);pg.set_viewport_size({'width':1300,'height':800});pg.goto(BASE+'#g-n64-413');pg.wait_for_timeout(3000)
    pg.click('.gpost .gpb.a >> visible=true');pg.wait_for_timeout(600);pg.fill('#pprice','120');pg.click('[data-go]');pg.wait_for_timeout(1500)
    pg.evaluate("document.getElementById('celeb')&&document.getElementById('celeb').remove()")
    pg.click('.dpb .dpme[aria-label^="Want at $120"]');pg.wait_for_timeout(2500)
    P=[]
    for nm,bg in OPTS:
        pg.evaluate("document.getElementById('mkst')&&document.getElementById('mkst').remove()")
        if bg:pg.evaluate("c=>{const s=document.createElement('style');s.id='mkst';s.textContent=c;document.head.appendChild(s)}",f"html body #app .ppw .ppg.want .pphead.pphero:is({Z},div){{background:{bg}!important;box-shadow:inset 0 0 0 1px rgba(245,184,46,{'.55' if nm[0]=='E' else '.16'})!important}}")
        pg.wait_for_timeout(200);r=pg.evaluate("(()=>{const r=document.querySelector('.pphead').getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
        p=D+'v%s.png'%nm[0];pg.screenshot(path=p,clip={'x':r[0]-10,'y':r[1]-10,'width':r[2]+20,'height':r[3]+20});P.append((nm,p))
    ims=[Image.open(p) for _,p in P];w,h=ims[0].size
    o=Image.new('RGB',(w*2+30,(h+30)*3+10),'#0B1020');d=ImageDraw.Draw(o)
    for i,(nm,_) in enumerate(P):
        x=10+(i%2)*(w+10);y=10+(i//2)*(h+30);d.text((x+4,y+6),nm,fill='white');o.paste(ims[i],(x,y+22))
    o.save(D+'options2.png')
