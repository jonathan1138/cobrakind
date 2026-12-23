# Mock (JD, Dec 23 14:55): calmer holding rows (no ⋯, plain Public, quiet Paid, no "· N wants") and a simpler collection card
# (no "7 of 7 on your profile", ⋯ beside the gear, bottom Stats / Manage / Add in the Add style). Injected into the real page.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw,ImageFont
OUT='tools/mock/dec23/collcard/'
CH='<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 17l5-5 4 3 8-8"/><path d="M15 7h5v5"/></svg>'
MG='<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/></svg>'
ROW=r"""(v)=>{const I='!important;';
const st=document.createElement('style');st.textContent='html body .pfw .pfr details.pfm{display:none!important}html body .pfw .pfr .pfpub.mk2::before{display:none!important}';document.head.appendChild(st);
const q='background:transparent'+I+'border:0'+I+'box-shadow:none'+I+'padding:0'+I+'height:auto'+I+'min-height:0'+I;
document.querySelectorAll('.pfw .pfr').forEach(r=>{
 const m=r.querySelector('.pfmx');if(m)m.textContent=m.textContent.replace(/ · \d+ wants?/,'').replace(/ · sold .*$/,v==='R2'?'':'$&');
 const pq=r.querySelector('.pfpdq');if(pq){pq.setAttribute('style',q+'color:rgba(232,237,247,.5)'+I+'font:500 12.5px Inter,sans-serif'+I);pq.textContent='+ Price paid'}
 const pv=r.querySelector('.pfpdv');if(pv){pv.setAttribute('style',q+'color:rgba(232,237,247,.5)'+I+'font:500 12.5px Inter,sans-serif'+I);pv.querySelectorAll('b').forEach(x=>x.setAttribute('style','color:inherit'+I+'font-weight:500'+I))}
 const pb=r.querySelector('.pfpub');if(pb){const on=pb.classList.contains('on');pb.classList.add('mk2');
  pb.setAttribute('style',q+'display:inline-flex'+I+'align-items:center'+I+'gap:7px'+I+'color:'+(v==='R2'?'rgba(232,237,247,.6)':'#E8EDF7')+I+'font:500 13px Inter,sans-serif'+I);
  pb.innerHTML=v==='R2'?(on?'On profile':'Private'):'<i style="width:28px;height:16px;border-radius:8px;position:relative;display:inline-block;background:'+(on?'rgba(232,237,247,.85)':'rgba(232,237,247,.2)')+'"><i style="position:absolute;top:2px;'+(on?'right:2px':'left:2px')+';width:12px;height:12px;border-radius:50%;background:#1b2745"></i></i>'+(on?'Public':'Private')}
 const rv=r.querySelector('.pfrv');if(rv)rv.style.setProperty('gap','10px','important')})
}"""
CARD=r"""(v)=>{const CH=%r,MG=%r;const I='!important;';const k=document.querySelector('.pfk');if(k)k.remove();
const tr=document.querySelector('.pftr'),g=tr.querySelector('.pfgear');const a=document.querySelector('.pfacts');const more=a.querySelector('details.pfmore');
const dots=document.createElement('button');dots.type='button';dots.innerHTML=more.querySelector('summary').innerHTML;dots.setAttribute('style',getComputedStyle(g).cssText?'':'');
const gs=getComputedStyle(g);dots.setAttribute('style','width:'+gs.width+I+'height:'+gs.height+I+'border-radius:50%%'+I+'border:0'+I+'display:grid'+I+'place-items:center'+I+'background:'+gs.backgroundColor+I+'color:'+gs.color+I);
tr.insertBefore(dots,g);tr.style.setProperty('gap','10px','important');
const pl=document.querySelector('.pfpl');if(pl)pl.remove();
const add=a.querySelector('.pfadd'),as=getComputedStyle(add);
const mk=(ic,t)=>{const b=document.createElement('button');b.type='button';b.innerHTML=ic+'<span>'+t+'</span>';b.setAttribute('style','flex:1 1 0'+I+'display:inline-flex'+I+'align-items:center'+I+'justify-content:center'+I+'gap:7px'+I+'height:44px'+I+'border-radius:22px'+I+'background:transparent'+I+'border:1px solid rgba(255,255,255,.26)'+I+'color:'+(v==='C1'?'#4ADE80':'#E8EDF7')+I+'font:600 14px Inter,sans-serif'+I+'min-width:0'+I+'padding:0 10px'+I);return b};
const PL='<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>';
a.innerHTML='';a.setAttribute('style','display:flex'+I+'gap:10px'+I);a.append(mk(CH,'Stats'),mk(MG,'Manage'),mk(PL,'Add'));
if(v==='C2'){const b=a.lastChild;b.style.setProperty('color','#4ADE80','important')}
}"""%(CH,MG)
def sheet(items,out,cols=2):
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
    ims=[(t,Image.open(OUT+f)) for t,f in items];w=max(i.width for _,i in ims)
    rows=[ims[i:i+cols] for i in range(0,len(ims),cols)];H=sum(max(i.height for _,i in r)+60 for r in rows)
    S=Image.new('RGB',(w*cols+20*(cols-1),H),(255,255,255));d=ImageDraw.Draw(S);y=0
    for r in rows:
        x=0
        for t,i in r:d.text((x+8,y+14),t,fill=(20,20,20),font=F);S.paste(i,(x,y+56));x+=w+20
        y+=max(i.height for _,i in r)+60
    S.save(out)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def fresh():
        ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#coll-mystuff');pg.wait_for_timeout(3000);return ctx,pg
    for v in ['now','C1','C2']:
        ctx,pg=fresh()
        if v!='now':pg.evaluate(CARD,v);pg.wait_for_timeout(200)
        r=pg.evaluate("()=>{const r=document.querySelector('.pfb').getBoundingClientRect();return [r.top,r.height]}")
        pg.screenshot(path=OUT+'c2-'+v+'.png',clip={'x':0,'y':r[0]-6,'width':420,'height':r[1]+12});ctx.close()
    for v in ['now','R1','R2']:
        ctx,pg=fresh()
        if v!='now':pg.evaluate(ROW,v);pg.wait_for_timeout(250)
        r=pg.evaluate("()=>document.querySelector('.pfr').getBoundingClientRect().top")
        pg.screenshot(path=OUT+'r2-'+v+'.png',clip={'x':0,'y':r-8,'width':420,'height':400});ctx.close()
sheet([('Card now','c2-now.png'),('Card 1  green on Add only','c2-C2.png'),('Card 2  all green like Add','c2-C1.png')],OUT+'card-simple.png',3)
sheet([('Rows now','r2-now.png'),('Rows 1  plain Public, quiet Paid','r2-R1.png'),('Rows 2  quietest','r2-R2.png')],OUT+'rows-simple.png',3)
