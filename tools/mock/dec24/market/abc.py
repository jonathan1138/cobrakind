# Mock only: Trends list, three ways to show the side (A coloured prices, B coloured labels, C neutral + dot), dark and light, desktop + phone.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
import io
from PIL import Image,ImageDraw
D='tools/mock/dec24/market/'
BASEC=open(D+'market.css').read()
Z='#zz'*90
def S(sel,tag,body): return f"html body #app {sel}:is({Z},{tag}){{{body}}}\n"
A=''
B=(S('.hotb.mpb .hrow>.hsd>b','b','color:var(--n-t1)!important;font-weight:600!important')
  +S('.hotb.mpb .hrow>.hsd.a>small','small','color:var(--x-want)!important;font-weight:500!important')
  +S('.hotb.mpb .hrow>.hsd.b>small','small','color:var(--x-sell)!important;font-weight:500!important'))
C=(S('.hotb.mpb .hrow>.hsd>b','b','color:var(--n-t1)!important;font-weight:600!important')
  +S('.hotb.mpb .hrow>.hsd>small','small','color:var(--n-t2)!important;font-weight:500!important')
  +f"html body #app .hotb.mpb .hrow>.hsd>small:is({Z},small)::before{{content:'';display:inline-block;width:6px;height:6px;border-radius:50%;margin-right:5px;vertical-align:1px;background:var(--x-want)}}\n"
  +f"html body #app .hotb.mpb .hrow>.hsd.b>small:is({Z},small)::before{{background:var(--x-sell)}}\n")
V=[('A coloured prices',A),('B coloured labels, neutral prices',B),('C neutral, small dot',C)]
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (False,True):
        rows=[]
        for L in (False,True):
            ims=[]
            for nm,css in V:
                ctx,pg,errs=page(br,ph,L,SEED+';'+IMG+W)
                if not ph:pg.set_viewport_size({'width':1300,'height':900})
                pg.goto(BASE+'#games');pg.wait_for_timeout(3500)
                pg.add_style_tag(content=BASEC+css);pg.wait_for_timeout(300)
                r=pg.evaluate("(()=>{const e=document.querySelector('.hotb.mpb a.hrow');e.scrollIntoView({block:'start'});window.scrollBy(0,-60);const r=document.querySelector('.hotb.mpb a.hrow').getBoundingClientRect(),p=document.querySelector('.hotb.mpb').getBoundingClientRect();return [p.x,r.y-10,p.width]})()")
                pg.wait_for_timeout(300)
                hh=520 if not ph else 640
                ims.append(Image.open(io.BytesIO(pg.screenshot(clip={'x':r[0],'y':max(0,r[1]),'width':r[2],'height':hh}))));ctx.close()
            rows.append((('light' if L else 'dark'),ims))
        w,h=rows[0][1][0].size;sc=.5 if not ph else .5;PW,PH=int(w*sc),int(h*sc)
        o=Image.new('RGB',(PW*3+40,(PH+30)*2+10),'#777');d=ImageDraw.Draw(o)
        for i,(m,ims) in enumerate(rows):
            for j,im in enumerate(ims):
                x=10+j*(PW+10);y=24+i*(PH+30);d.text((x,y-16),V[j][0]+' - '+m,fill='white');o.paste(im.resize((PW,PH)),(x,y))
        o.save(D+f"abc_{'phone' if ph else 'desktop'}.png")
