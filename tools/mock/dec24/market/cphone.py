# Mock only: phone Trends, option C (neutral + dot) with four price weights/sizes, dark and light.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
import io
from PIL import Image,ImageDraw
D='tools/mock/dec24/market/'
exec(open(D+'abc.py').read().split("V=[")[0].split("D='tools/mock/dec24/market/'")[1])
def P(size,wt): return S('.hotb.mpb .hrow>.hsd>b','b',f'color:var(--n-t1)!important;font-size:{size}px!important;font-weight:{wt}!important')
V=[('C1 16px semibold (as before)',C+P(16,600)),('C2 16px regular',C+P(16,400)),('C3 14px semibold',C+P(14,600)),('C4 14px medium',C+P(14,500))]
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    rows=[]
    for L in (False,True):
        ims=[]
        for nm,css in V:
            ctx,pg,errs=page(br,True,L,SEED+';'+IMG+W);pg.goto(BASE+'#games');pg.wait_for_timeout(3500)
            pg.add_style_tag(content=BASEC+css);pg.wait_for_timeout(300)
            r=pg.evaluate("(()=>{const e=document.querySelector('.hotb.mpb a.hrow');e.scrollIntoView({block:'start'});window.scrollBy(0,-60);const r=document.querySelector('.hotb.mpb a.hrow').getBoundingClientRect(),p=document.querySelector('.hotb.mpb').getBoundingClientRect();return [p.x,r.y-10,p.width]})()")
            pg.wait_for_timeout(300)
            ims.append(Image.open(io.BytesIO(pg.screenshot(clip={'x':r[0],'y':max(0,r[1]),'width':r[2],'height':520}))));ctx.close()
        rows.append((('light' if L else 'dark'),ims))
    w,h=rows[0][1][0].size;sc=.5;PW,PH=int(w*sc),int(h*sc)
    o=Image.new('RGB',(PW*4+50,(PH+30)*2+10),'#777');d=ImageDraw.Draw(o)
    for i,(m,ims) in enumerate(rows):
        for j,im in enumerate(ims):
            x=10+j*(PW+10);y=24+i*(PH+30);d.text((x,y-16),V[j][0]+' - '+m,fill='white');o.paste(im.resize((PW,PH)),(x,y))
    o.save(D+'c_phone.png')
