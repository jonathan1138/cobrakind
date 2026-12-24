# Mock only: four ways to make the board's Map button stand out, no gradients. Item page board header, dark/light, desktop/phone.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
import io
from PIL import Image,ImageDraw
D='tools/mock/dec24/map/'
Z='#zz'*44
def M(body,i='',cnt=''):
    return (f"html body #app .hmbook .mapcta:is({Z},button){{{body}}}"
            f"html body #app .hmbook .mapcta:is({Z},button) svg{{{i}}}"
            f"html body #app .hmbook .mapcta:is({Z},button)>i{{{cnt}}}")
V=[('now',''),
 ('A  inverse fill',M('background:var(--n-t1)!important;color:var(--n-bg)!important;border:0!important;box-shadow:none!important;font-weight:700!important','color:var(--n-bg)!important;stroke:var(--n-bg)!important','background:var(--n-bg)!important;color:var(--n-t1)!important')),
 ('B  raised + ring',M('background:var(--n-s3)!important;color:var(--n-t1)!important;border:0!important;box-shadow:inset 0 0 0 1.5px var(--n-t3)!important;font-weight:700!important','color:var(--n-t1)!important','background:var(--n-t1)!important;color:var(--n-bg)!important')),
 ('C  bold outline',M('background:transparent!important;color:var(--n-t1)!important;border:0!important;box-shadow:inset 0 0 0 1.5px var(--n-t1)!important;font-weight:700!important','color:var(--n-t1)!important','background:var(--n-s3)!important;color:var(--n-t1)!important')),
 ('D  up-green fill',M('background:var(--x-up)!important;color:var(--n-on)!important;border:0!important;box-shadow:none!important;font-weight:700!important','color:var(--n-on)!important;stroke:var(--n-on)!important','background:var(--n-on)!important;color:var(--x-up)!important'))]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for L in (False,True):
        for ph in (False,True):
            cells=[]
            for name,css in V:
                ctx,pg,errs=page(b,ph,L,SEED+';'+IMG+W)
                pg.goto(BASE+'#g-nes-46');pg.wait_for_timeout(3000)
                if css:pg.add_style_tag(content=css);pg.wait_for_timeout(200)
                r=pg.evaluate("()=>{const e=document.querySelector('.hmbook .hmobh, .hmbook .dph')||document.querySelector('.mapcta').parentElement;e.scrollIntoView({block:'center'});const q=e.getBoundingClientRect();return [q.left,q.top,q.width,q.height]}")
                pg.wait_for_timeout(300)
                r=pg.evaluate("()=>{const e=document.querySelector('.hmbook .hmobh, .hmbook .dph');const q=e.getBoundingClientRect();return [q.left,q.top,q.width,q.height]}")
                x,y,w,h=r;pad=40
                im=Image.open(io.BytesIO(pg.screenshot(clip={'x':max(0,x-10),'y':max(0,y-14),'width':w+20,'height':h+pad+60})))
                cells.append((name,im));ctx.close()
            PW=max(i.width for _,i in cells);H=sum(i.height+26 for _,i in cells)
            o=Image.new("RGB",(PW+20,H+10),'#777');d=ImageDraw.Draw(o);yy=6
            for n,i in cells:d.text((12,yy),n+(' - light' if L else ' - dark'),fill='white');o.paste(i,(10,yy+18));yy+=i.height+26
            sc=.6 if not ph else .5
            o=o.resize((int(o.width*sc),int(o.height*sc)));o.save(D+f"{'light' if L else 'dark'}_{'phone' if ph else 'desktop'}.png")
