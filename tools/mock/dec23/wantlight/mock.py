exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw
D='tools/mock/dec23/wantlight/'
Z='#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz'
G="radial-gradient(120% 150% at 100% 0%,rgba(208,134,29,.44),transparent 62%),radial-gradient(90% 120% at 0% 100%,rgba(208,134,29,.20),transparent 60%)"
OPTS=[('1 Now',None),('2 Cool white','#F4F6F9','#E7EAF0'),('3 Soft white','#F7F7F8','#ECEDF0'),('4 Warm white','#F8F7F4','#EDEAE4'),('5 Cream','#FBF8F2','#F0EADF'),('6 Hint of blue','#F2F5FA','#E3E8F1')]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,False,True,SEED+';'+IMG+W);pg.set_viewport_size({'width':1300,'height':800});pg.goto(BASE+'#g-n64-413');pg.wait_for_timeout(3000)
    pg.click('.dpb .dpc.a:not(.dpme)');pg.wait_for_timeout(2500)
    P=[]
    for o in OPTS:
        pg.evaluate("document.getElementById('mkst')&&document.getElementById('mkst').remove()")
        if o[1]:pg.evaluate("c=>{const s=document.createElement('style');s.id='mkst';s.textContent=c;document.head.appendChild(s)}",f"html body #app .ppw .ppg.want .pphead.pphero:is({Z},div){{background:{G},linear-gradient(160deg,{o[1]},{o[2]})!important}}")
        pg.wait_for_timeout(200);r=pg.evaluate("(()=>{const r=document.querySelector('.pphead').getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
        p=D+'o%s.png'%o[0][0];pg.screenshot(path=p,clip={'x':r[0]-10,'y':r[1]-10,'width':r[2]+20,'height':r[3]+20});P.append((o[0],p))
    ims=[Image.open(p) for _,p in P];w,h=ims[0].size
    o=Image.new('RGB',(w*2+30,(h+30)*3+10),'#EDEEF1');d=ImageDraw.Draw(o)
    for i,(nm,_) in enumerate(P):
        x=10+(i%2)*(w+10);y=10+(i//2)*(h+30);d.text((x+4,y+6),nm,fill='black');o.paste(ims[i],(x,y+22))
    o.save(D+'options.png')
