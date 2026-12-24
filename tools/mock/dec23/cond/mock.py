# Mock (JD, Dec 23 19:59): condition as important as price on the L2 board, and "Any" as a view filter. Real item page, rows changed in place.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw,ImageFont
OUT='tools/mock/dec23/cond/'
JS=r"""([v,phone,light])=>{
const CONDS=['Complete in box','Loose','Sealed','Game and box','Complete in box','Loose','Complete in box','Sealed','Game and box','Loose','Complete in box','Game and box'];
const ink=light?'#0E1524':'#FFFFFF';
// the condition picker gets Any, chosen
if(!phone){const gb=[...document.querySelectorAll('.gp .gpcur .gpb')].pop();if(gb){gb.querySelectorAll('.pill').forEach(p=>p.classList.remove('on'));const a=document.createElement('button');a.className='pill on';a.textContent='Any';gb.prepend(a)}}
else{const sel=[...document.querySelectorAll('#app *')].find(e=>e.children.length===0&&e.textContent.trim()==='Complete in box'&&e.closest('.gsegrow,.ghead,.gp,.ctlrow'));if(sel)sel.textContent='Any'}
let k=0;
document.querySelectorAll('.dpb:not(.rvb) .hmc.dpc').forEach(c=>{const want=c.classList.contains('a');const cond=CONDS[k++%CONDS.length]+(want?' or better':'');
 if(!phone){const sm=c.querySelector('.dpn>small');if(!sm)return;const parts=sm.textContent.split(' · ').filter(t=>!/Complete|Loose|Sealed|Game and box/.test(t));
  if(v==='A'){sm.innerHTML=`<span style="display:block;font:700 13.5px Inter,sans-serif;color:${ink};margin:2px 0 1px">${cond}</span>${parts.join(' · ')}`}
  else{sm.innerHTML=`<span style="display:inline-flex;align-items:center;height:20px;padding:0 8px;margin:3px 6px 1px 0;border-radius:10px;font:700 12px Inter,sans-serif;color:${ink};box-shadow:inset 0 0 0 1.5px ${light?'rgba(14,21,36,.35)':'rgba(255,255,255,.45)'}">${cond}</span>${parts.join(' · ')}`}
  c.style.minHeight='74px'}
 else{const st=c.querySelector('.dpst');if(!st)return;const sm=st.querySelector('small');const px=st.querySelector('.dppx');const short=cond.replace(' or better','+');
  const el=document.createElement('span');
  el.setAttribute('style',v==='A'?`display:block;font:700 12px/1.2 Inter,sans-serif;color:${ink};margin:1px 0 1px;white-space:nowrap`:`display:inline-flex;align-self:${want?'flex-end':'flex-start'};height:18px;padding:0 7px;margin:2px 0;border-radius:9px;font:700 11px Inter,sans-serif;color:${ink};white-space:nowrap;box-shadow:inset 0 0 0 1.3px ${light?'rgba(14,21,36,.35)':'rgba(255,255,255,.45)'}`);
  el.textContent=short;px.after(el);c.style.minHeight='78px'}})}"""
def sheet(items,out,cols):
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
    ims=[(t,Image.open(f)) for t,f in items];w=max(i.width for _,i in ims)
    rows=[ims[i:i+cols] for i in range(0,len(ims),cols)];H=sum(max(i.height for _,i in r)+52 for r in rows)
    S=Image.new('RGB',(w*cols+20*(cols-1),H),(255,255,255));d=ImageDraw.Draw(S);y=0
    for r in rows:
        x=0
        for t,i in r:d.text((x+8,y+12),t,fill=(20,20,20),font=F);S.paste(i,(x,y+50));x+=w+20
        y+=max(i.height for _,i in r)+52
    S.save(out)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in (True,False):
        for v in ('A','B'):
            for light in ((False,True) if v=='A' else (False,)):
                ctx,pg,errs=page(b,phone,light,SEED+';'+IMG+W)
                if not phone: pg.set_viewport_size({'width':1300,'height':900})
                pg.goto(BASE+'#g-n64-413');pg.wait_for_timeout(3000)
                pg.evaluate(JS,[v,phone,light]);pg.wait_for_timeout(300)
                y=pg.evaluate("document.querySelector('.dpb:not(.rvb)').getBoundingClientRect().top+scrollY-(innerWidth<761?330:200)");pg.evaluate(f"scrollTo(0,{y})");pg.wait_for_timeout(400)
                f=OUT+f"{'p' if phone else 'd'}{v}{'l' if light else 'd'}.png";pg.screenshot(path=f);ctx.close()
sheet([('A  bold line · dark',OUT+'pAd.png'),('A · light',OUT+'pAl.png'),('B  outlined chip · dark',OUT+'pBd.png')],OUT+'phone.png',3)
sheet([('A  bold line of its own · dark',OUT+'dAd.png'),('A · light',OUT+'dAl.png'),('B  outlined chip · dark',OUT+'dBd.png')],OUT+'desktop.png',1)
