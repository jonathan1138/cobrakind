# Mock (JD, Dec 23 17:20 "desktop: a better way to post a want and post a sell, not I want this / Sell Mine; most important buttons in the
# system"): four places for two clear buttons on an item page, injected into the real page (Super Mario 64, desktop light and dark).
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw,ImageFont
OUT='tools/mock/dec23/'
JS=r"""([v,light])=>{const I='!important;';const W=light?'#A35A00':'#F5B82E',WT=light?'#fff':'#1A1205',S=light?'#00687F':'#67E8F9',ST=light?'#fff':'#04212A';
const PL='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>';
const TG='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12V4h8l9 9-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/></svg>';
const btn=(bg,fg,ic,t,sub,extra)=>`<button type="button" style="display:flex;align-items:center;gap:12px;border:0;border-radius:16px;background:${bg};color:${fg};padding:12px 18px;font:700 17px Inter,sans-serif;cursor:pointer;text-align:left;box-shadow:0 4px 14px ${light?'rgba(0,0,0,.14)':'rgba(0,0,0,.4)'};${extra||''}"><span style="display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:${fg===('#fff')?'rgba(255,255,255,.18)':'rgba(0,0,0,.12)'}">${ic}</span><span style="display:flex;flex-direction:column;gap:2px">${t}<small style="font:500 12.5px Inter,sans-serif;opacity:.85">${sub}</small></span></button>`;
const act=document.querySelector('.dpact');const top=act&&act.closest('.dpb');
const hide=()=>{if(act)act.style.setProperty('display','none','important')};
if(v==='A'){hide();const h=document.querySelector('#app .w .ghead')||document.querySelector('#app h1').closest('div');const box=document.createElement('div');
 box.setAttribute('style','position:absolute'+I+'right:28px'+I+'top:24px'+I+'width:300px'+I+'display:flex'+I+'flex-direction:column'+I+'gap:10px'+I+'padding:16px'+I+'border-radius:20px'+I+`background:${light?'#fff':'#1B2540'}`+I+`box-shadow:0 0 0 1px ${light?'rgba(0,0,0,.08)':'rgba(255,255,255,.12)'},0 10px 30px ${light?'rgba(0,0,0,.08)':'rgba(0,0,0,.35)'}`+I+'z-index:5'+I);
 box.innerHTML=`<p style="margin:0 0 2px;font:600 11px Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;opacity:.6">Trade this item</p>`+btn(W,WT,PL,'Post a want','Top want $139 · 11 buyers','width:100%')+btn(S,ST,TG,'Post a sell','Lowest ask $228 · 14 sellers','width:100%')+`<p style="margin:2px 0 0;font:500 12.5px Inter,sans-serif;opacity:.7;text-align:center">Spread $89 · Fair value $166</p>`;
 const host=document.querySelector('#app h1').closest('.w')||document.querySelector('#app .w');host.style.setProperty('position','relative','important');host.appendChild(box)}
if(v==='B'){hide();const bar=document.createElement('div');bar.setAttribute('style','display:grid'+I+'grid-template-columns:1fr auto 1fr'+I+'gap:12px'+I+'align-items:center'+I+'margin:0 0 14px'+I);
 bar.innerHTML=btn(W,WT,PL,'Post a want','Top want $139 · 11 buyers','width:100%;justify-content:flex-start')+`<span style="display:flex;flex-direction:column;align-items:center;gap:2px;font:500 12px Inter,sans-serif;opacity:.75">Spread<b style="font:700 18px Inter,sans-serif;opacity:1">$89</b></span>`+btn(S,ST,TG,'Post a sell','Lowest ask $228 · 14 sellers','width:100%;flex-direction:row-reverse;text-align:right;justify-content:flex-start');
 top.insertBefore(bar,top.firstChild)}
if(v==='C'){hide();const st=[...document.querySelectorAll('#app *')].find(e=>/^Last price/.test(e.textContent.trim())&&e.children.length>=3);const strip=st||document.querySelector('#app .w');
 const w=document.createElement('div');w.setAttribute('style','display:flex'+I+'gap:10px'+I+'margin:14px 0 0'+I);w.innerHTML=btn(W,WT,PL,'Post a want','Name what you’d pay','flex:1')+btn(S,ST,TG,'Post a sell','Name your price','flex:1');
 const h1=document.querySelector('#app h1');const meta=h1.parentElement;const tgt=[...meta.querySelectorAll('*')].find(e=>/Add Stock Photo/.test(e.textContent)&&e.children.length>1)||meta;tgt.after(w)}
if(v==='D'){hide();const bar=document.createElement('div');bar.setAttribute('style','position:fixed'+I+'left:50%'+I+'bottom:18px'+I+'transform:translateX(-50%)'+I+'display:flex'+I+'align-items:center'+I+'gap:12px'+I+'padding:10px 10px 10px 18px'+I+'border-radius:22px'+I+`background:${light?'rgba(255,255,255,.92)':'rgba(27,37,64,.94)'}`+I+'backdrop-filter:blur(10px)'+I+`box-shadow:0 0 0 1px ${light?'rgba(0,0,0,.08)':'rgba(255,255,255,.12)'},0 12px 40px rgba(0,0,0,.25)`+I+'z-index:50'+I);
 bar.innerHTML=`<span style="display:flex;flex-direction:column;font:600 14px Inter,sans-serif;margin-right:8px">Super Mario 64<small style="font:500 12px Inter,sans-serif;opacity:.7">Fair value $166 · Spread $89</small></span>`+btn(W,WT,PL,'Post a want','Top want $139')+btn(S,ST,TG,'Post a sell','Lowest ask $228');document.body.appendChild(bar)}
}"""
def sheet(items,out,cols=2):
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
    ims=[(t,Image.open(f)) for t,f in items];w=max(i.width for _,i in ims)
    rows=[ims[i:i+cols] for i in range(0,len(ims),cols)];H=sum(max(i.height for _,i in r)+60 for r in rows)
    S=Image.new('RGB',(w*cols+20*(cols-1),H),(255,255,255));d=ImageDraw.Draw(S);y=0
    for r in rows:
        x=0
        for t,i in r:d.text((x+8,y+14),t,fill=(20,20,20),font=F);S.paste(i,(x,y+56));x+=w+20
        y+=max(i.height for _,i in r)+60
    S.save(out)
L=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (True,False):
        for v in ['A','B','C','D']:
            ctx,pg,errs=page(b,False,light,SEED+';'+IMG+W);pg.set_viewport_size({'width':1100,'height':900});pg.goto(BASE+'#g-n64-413');pg.wait_for_timeout(3500)
            pg.evaluate(JS,[v,light]);pg.wait_for_timeout(300)
            if v in('B','D'):pg.evaluate("window.scrollTo(0,420)");pg.wait_for_timeout(300)
            f=OUT+f"postdesk-{'l' if light else 'd'}{v}.png";pg.screenshot(path=f);L.append(f);ctx.close()
names={'A':'A  trade card beside the title','B':'B  split bar over the board','C':'C  two big buttons under the facts','D':'D  floating bar at the bottom'}
for light in (True,False):
    sheet([(names[v],OUT+f"postdesk-{'l' if light else 'd'}{v}.png") for v in 'ABCD'],OUT+('postdesk-light.png' if light else 'postdesk-dark.png'))
