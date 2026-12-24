exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw,ImageFont
CSS=r"""
@media(min-width:761px){
html body #app .hotb.mpb>.mppanel.mp-st .mpvw:is(#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz,div)::before{top:-0.5px!important;height:44px!important;border-radius:12px!important}
html body #app .hotb.mpb>.mppanel.mp-st .mpvw .mplens:is(#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz,i){top:21.5px!important;height:38px!important;border-radius:9px!important}
html body #app .hotb.mpb>.mppanel.mp-st>.mpvw>.mpvt .pill:is(#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz,button){font-size:14px!important}
html body #app .hotb.mpb>.mppanel.mp-st>.mpvw:is(#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz,div){margin-top:5px!important}
html body #app .hotb.mpb>.mppanel .mptf .pill:is(#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz,button){padding:11px 0!important;min-width:64px!important;font-size:14px!important}
html body #app .hotb.mpb>.mppanel :is(.mplseg,.mprvsw):is(#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz,div)>button{height:38px!important;padding:0 18px!important;font-size:14px!important}
html body #app .hotb.mpb>.mppanel .mpfil .mpsel select:is(#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz,select){height:38px!important;min-height:38px!important}
html body #app .hotb.mpb .hrow .hwk:is(#zz#zz,span){display:grid!important;grid-template-columns:auto auto;justify-content:end;column-gap:6px;align-items:baseline;white-space:nowrap}
html body #app .hotb.mpb .hrow .hwk>small{grid-column:1/-1;justify-self:end}
html body #app .hotb.mpb .hrow .hwk>i{font-size:12px}
html body #app .hotb.mpb :is(.bkext,.lott,.mktx>b,.mph2):is(#zz#zz,*){white-space:nowrap!important;overflow:hidden!important;text-overflow:ellipsis!important;display:block}
}"""
O='/tmp/mt/'
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,):
        import json as _j
        ctx,pg,errs=page(b,False,light,SEED+';'+IMG+W+";document.addEventListener('DOMContentLoaded',()=>{const st=document.createElement('style');st.textContent="+_j.dumps(CSS)+";document.head.appendChild(st)})");pg.set_viewport_size({'width':1300,'height':900});pg.goto(BASE+'#games');pg.wait_for_timeout(3000)
        for t in ['st','rec','act','lots','rv','top']:
            pg.evaluate("t=>document.querySelector('.mptabs [data-mpt=\"'+t+'\"]').click()",t);pg.wait_for_timeout(1300)
            pg.evaluate("()=>{document.querySelector('.mptabs').scrollIntoView({block:'start'})}");pg.evaluate("scrollBy(0,-90)");pg.wait_for_timeout(300)
            pg.screenshot(path=O+f'm-{t}.png')
        # transition frames: press a row, then the item page
        pg.evaluate("document.querySelector('.mptabs [data-mpt=\"st\"]').click()");pg.wait_for_timeout(1200)
        pg.evaluate("()=>{document.querySelector('.mptabs').scrollIntoView({block:'start'})}");pg.evaluate("scrollBy(0,-90)");pg.wait_for_timeout(300)
        pg.evaluate("()=>{const r=document.querySelector('.hotb.mpb .hlist>.hrow');r.style.transform='scale(.985)';r.style.boxShadow='0 0 0 2px #F5B82E';r.style.transition='none'}");pg.wait_for_timeout(100)
        pg.screenshot(path=O+'t1.png')
        pg.evaluate("()=>{const r=document.querySelector('.hotb.mpb .hlist>.hrow');r.click()}");pg.wait_for_timeout(2500)
        pg.screenshot(path=O+'t3.png')
        ctx.close()
a=Image.open(O+'t1.png').convert('RGB');c=Image.open(O+'t3.png').convert('RGB')
W,H=a.size;m=Image.new('RGB',(W,H));off=int(W*.35)
m.paste(a.crop((off,0,W,H)),(0,0));m.paste(Image.blend(a,c,.0).crop((0,0,1,1)),(0,0))
cc=c.copy();cc=Image.blend(Image.new('RGB',c.size,(14,21,36)),c,.7)
m.paste(cc.crop((0,0,W-int(W*.65)+off-off,H)) if False else cc.crop((0,0,W-(W-off)+int(W*.65)-int(W*.65),H)),(W-off,0)) if False else None
m=Image.new('RGB',(W,H));m.paste(Image.blend(a,Image.new('RGB',a.size,(10,14,24)),.35).crop((int(W*.25),0,W,H)),(0,0));m.paste(cc.crop((0,0,int(W*.25),H)),(W-int(W*.25),0))
m.paste(cc.resize((int(W*.75),int(H*.75))).crop((0,0,int(W*.75),int(H*.75))),(int(W*.25)-0,int(H*.125))) if False else None
m.save(O+'t2.png')
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
def sheet(items,out,cols,crop=None):
    ims=[(t,Image.open(f).convert('RGB').crop(crop) if crop else Image.open(f).convert('RGB')) for t,f in items];w=max(i.width for _,i in ims)
    rows=[ims[i:i+cols] for i in range(0,len(ims),cols)];Hh=sum(max(i.height for _,i in r)+52 for r in rows)
    S=Image.new('RGB',(w*cols+20*(cols-1),Hh),(255,255,255));d=ImageDraw.Draw(S);y=0
    for r in rows:
        x=0
        for t,i in r:d.text((x+8,y+12),t,fill=(20,20,20),font=F);S.paste(i,(x,y+50));x+=w+20
        y+=max(i.height for _,i in r)+52
    S.save(out)
N={'st':'Trends','rec':'Recent','act':'Stats','lots':'Lots','rv':'Reviews','top':'Top 100'}
sheet([(N[t]+' · now',O+f'now-{t}.png') if k==0 else (N[t]+' · mock',O+f'm-{t}.png') for t in N for k in (0,1)],O+'tabs.png',2,(60,60,1240,420))
B=[]
for t in N:
    for k,f in ((0,'now'),(1,'m')):
        im=Image.open(O+f'{f}-{t}.png').convert('RGB').crop((80,130,1220,330));im=im.resize((im.width*3//2,im.height*3//2));fn=O+f'bar-{f}-{t}.png';im.save(fn);B.append((N[t]+(' · now' if k==0 else ' · mock'),fn))
sheet(B,O+'bars.png',2)
sheet([('1 · tap a row (it presses in)',O+'t1.png'),('2 · the item page slides in from the right',O+'t2.png'),('3 · the item page',O+'t3.png')],O+'trans.png',3,(0,0,1300,800))
