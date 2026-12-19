# Dec 19 mock: how your own post stands out on an item's board. Writes /tmp/ks/mine_<theme>.png (now / a / b / c side by side)
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
now=int(time.time()*1000)
posts=[{'id':now-10,'side':'bid','title':'F-Zero','price':205,'cat':'retro-video-games','href':'#g-snes-431','item':'snes431','condName':'Complete in box','cond':1,'days':'30 days','ts':now}]
INIT="try{localStorage.setItem('ck-posts',%s)}catch(e){}"%json.dumps(json.dumps(posts))
CSS=open('/home/claude/cobrakind/tools/mock/minepost.css').read()
CHIP="""(()=>{document.querySelectorAll('.mkmine').forEach(x=>x.remove());const B=[...document.querySelectorAll('.hmbook')].find(b=>b.getBoundingClientRect().height>0);if(!B)return 'no board';const cells=[...B.querySelectorAll('.hmob .hmc.a')].filter(c=>c.querySelector('.dppx'));const m=B.querySelector('.hmob .hmc.a.dpme');const k=cells.indexOf(m)+1,n=cells.length;const ord=k===1?'1st':k===2?'2nd':k===3?'3rd':k+'th';
const h=B.querySelector('.hmobh');const d=document.createElement('div');d.className='mkmine';d.innerHTML=`<button type="button"><b>Your want</b> $205 <i>· ${ord} of ${n} · Show</i></button>`;h.after(d);return k+'/'+n})()"""
LAB={'':'Now','a':'A  Ring + You pill','b':'B  Spotlight (ring + tint)','c':'C  Spotlight + find-mine chip'}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (True,False):
        ctx,pg,errs=page(b,True,light,INIT);gfonts.use(pg);cdp=ctx.new_cdp_session(pg)
        T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
        pg.goto(BASE+'#home');pg.wait_for_timeout(1000);go(pg,'#g-snes-431',3500)
        pg.evaluate("css=>{const s=document.createElement('style');s.textContent=css;document.head.appendChild(s)}",CSS)
        pg.evaluate(CHIP)
        T('touchStart',[{'x':200,'y':720}])
        for i in range(1,22):T('touchMove',[{'x':200,'y':720-i*30}]);pg.wait_for_timeout(16)
        T('touchEnd',[]);pg.wait_for_timeout(1500);print('chip',pg.evaluate(CHIP));pg.wait_for_timeout(300)
        shots=[]
        for v in ['','a','b','c']:
            pg.evaluate("v=>{const h=document.documentElement;if(v)h.dataset.mk=v;else delete h.dataset.mk}",v);pg.wait_for_timeout(350)
            p=f"/tmp/ks/mine_{v or 'now'}_{'L' if light else 'D'}.png";pg.screenshot(path=p,clip={'x':0,'y':55,'width':390,'height':560});shots.append((v,p))
        ims=[Image.open(p) for _,p in shots];W,H=ims[0].size;LH=60
        out=Image.new('RGB',(W*2+30,(H+LH)*2+30),'#ffffff' if light else '#0E1524');d=ImageDraw.Draw(out)
        f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28)
        for k,((v,_),im) in enumerate(zip(shots,ims)):
            x=(k%2)*(W+30);y=(k//2)*(H+LH+30);d.text((x+12,y+14),LAB[v],fill='#111' if light else '#eee',font=f);out.paste(im,(x,y+LH))
        out.save(f"/tmp/ks/mine_{'L' if light else 'D'}.png")
        print('light' if light else 'dark',[e for e in errs if 'ERR_FAILED' not in e][:2]);ctx.close()
    b.close()
