# Mock (JD, Dec 23 18:22): option C — Post a want / Post a sell under the item facts, buttons only as wide as their words. Phone + desktop, dark + light.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw,ImageFont
OUT='tools/mock/dec23/postc/'
import os;os.makedirs(OUT,exist_ok=True)
JS=r"""([light,phone,v])=>{const W=light?'#A35A00':'#F5B82E',WT=light?'#fff':'#1A1205',S=light?'#00687F':'#67E8F9',ST=light?'#fff':'#04212A';
const PL='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>';
const TG='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12V4h8l9 9-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/></svg>';
const sz=phone?(v==='B'?{ic:0,t:14,s:0,p:'0 16px 0 12px',g:6,h:38}:{ic:22,t:13,s:10.5,p:'6px 13px 6px 6px',g:7}):{ic:32,t:16,s:12,p:'10px 20px 10px 10px',g:10};
const btn=(bg,fg,ic,t,sub)=>sz.ic===0?`<button type="button" style="display:inline-flex;flex:none;align-items:center;gap:${sz.g}px;border:0;border-radius:19px;height:${sz.h}px;background:${bg};color:${fg};padding:${sz.p};font:700 ${sz.t}px Inter,sans-serif;white-space:nowrap;box-shadow:0 3px 10px ${light?'rgba(0,0,0,.12)':'rgba(0,0,0,.35)'}">${ic.replace(/width="16" height="16"/,'width="15" height="15"')}${t}</button>`:`<button type="button" style="display:inline-flex;flex:none;align-items:center;gap:${sz.g}px;border:0;border-radius:${phone?13:16}px;background:${bg};color:${fg};padding:${sz.p};font:700 ${sz.t}px Inter,sans-serif;text-align:left;box-shadow:0 4px 14px ${light?'rgba(0,0,0,.14)':'rgba(0,0,0,.4)'}"><span style="display:grid;place-items:center;width:${sz.ic}px;height:${sz.ic}px;border-radius:50%;background:${fg==='#fff'?'rgba(255,255,255,.18)':'rgba(0,0,0,.12)'}">${ic}</span><span style="display:flex;flex-direction:column;gap:1px;white-space:nowrap">${t}<small style="font:500 ${sz.s}px Inter,sans-serif;opacity:.85">${sub}</small></span></button>`;
document.querySelectorAll('.dpact').forEach(a=>a.style.setProperty('display','none','important'));
const w=document.createElement('div');w.setAttribute('style',`display:flex;gap:10px;flex-wrap:wrap;${phone?'justify-content:center;flex-wrap:nowrap;grid-column:1/-1;width:100%;box-sizing:border-box;margin:16px 0 -4px':'margin:14px 0 0'}`);
w.innerHTML=btn(W,WT,PL,'Post a want','Name what you’d pay')+btn(S,ST,TG,'Post a sell','Name your price');
const h1=document.querySelector('#app h1');
if(phone){let st=[...document.querySelectorAll('#app *')].find(e=>!e.children.length&&e.textContent.trim()==='Last price');while(st&&!/Volume/.test(st.textContent))st=st.parentElement;st.before(w);w.style.gridArea='post';const g=st.parentElement;g.style.setProperty('grid-template-areas',getComputedStyle(g).gridTemplateAreas.replace('"figs figs"','"post post" "figs figs"'),'important')}
else{const meta=h1.parentElement;const tgt=[...meta.querySelectorAll('*')].find(e=>/Add Stock Photo/.test(e.textContent)&&e.children.length>1)||meta;tgt.after(w)}}"""
def sheet(items,out,cols):
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
    ims=[(t,Image.open(f)) for t,f in items];w=max(i.width for _,i in ims)
    rows=[ims[i:i+cols] for i in range(0,len(ims),cols)];H=sum(max(i.height for _,i in r)+60 for r in rows)
    S=Image.new('RGB',(w*cols+20*(cols-1),H),(255,255,255));d=ImageDraw.Draw(S);y=0
    for r in rows:
        x=0
        for t,i in r:d.text((x+8,y+14),t,fill=(20,20,20),font=F);S.paste(i,(x,y+56));x+=w+20
        y+=max(i.height for _,i in r)+60
    S.save(out)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone,v in ((True,'B'),):
        for light in (False,True):
            ctx,pg,errs=page(b,phone,light,SEED+';'+IMG+W)
            if not phone: pg.set_viewport_size({'width':1100,'height':900})
            pg.goto(BASE+'#g-n64-413');pg.wait_for_timeout(3500)
            pg.evaluate(JS,[light,phone,v]);pg.wait_for_timeout(400)
            pg.screenshot(path=OUT+f"{'p'+v if phone else 'd'}-{'l' if light else 'd'}.png");ctx.close()
sheet([('B above the price bar · dark',OUT+'pB-d.png'),('B · light',OUT+'pB-l.png')],OUT+'phone-above.png',2)
