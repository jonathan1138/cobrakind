# Mock (JD, Dec 23 15:43): the Add sheet's market control and list header. Injected into the real sheet with two markets ticked.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw,ImageFont
OUT='tools/mock/dec23/'
IC='<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.5"/></svg>'
JS=r"""([v,IC])=>{const I='!important;';const sh=document.querySelector('#intm .sheet');const lab=sh.querySelector('label.bsr'),bar=sh.querySelector('.admkbar'),btn=bar.querySelector('button');
const ph=sh.querySelector('#mkright .mkph');const names=['Arcade machines','Pinball machines'];
const pillHead=t=>{ph.setAttribute('style','background:transparent'+I+'border:0'+I+'padding:10px 0 6px'+I+'margin:0'+I);ph.innerHTML='<span style="display:inline-flex;align-items:center;height:30px;padding:0 14px;border-radius:15px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);font:600 13px Inter,sans-serif;color:#E8EDF7">'+t+'</span>'};
const textHead=t=>{ph.setAttribute('style','background:transparent'+I+'border:0'+I+'border-bottom:1px solid rgba(255,255,255,.08)'+I+'padding:14px 2px 8px'+I+'margin:0'+I);ph.innerHTML='<span style="font:600 11px Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:rgba(232,237,247,.55)">'+t+'</span>'};
const onlyKinds=()=>{sh.querySelectorAll('#mkright .mklist>.mkrow').forEach(r=>{const t=r.querySelector('b').textContent;if(!/Arcade machines|Pinball machines/.test(t))r.remove()})};
const pill='display:inline-flex'+I+'align-items:center'+I+'gap:8px'+I+'height:44px'+I+'padding:0 16px'+I+'border-radius:22px'+I+'border:1px solid rgba(255,255,255,.22)'+I+'background:rgba(255,255,255,.04)'+I+'color:#E8EDF7'+I+'font:600 14px Inter,sans-serif'+I;
if(v==='A'){const row=document.createElement('div');row.setAttribute('style','display:flex'+I+'gap:10px'+I+'align-items:center'+I+'margin:0 0 6px'+I);lab.parentNode.insertBefore(row,lab);row.appendChild(lab);lab.style.setProperty('flex','1 1 auto','important');lab.style.setProperty('margin','0','important');lab.style.setProperty('min-width','0','important');
 btn.setAttribute('style',pill+'flex:none'+I+'padding:0 14px'+I);btn.innerHTML=IC+'<span>2</span><i style="font-style:normal;opacity:.6;font-size:11px">▾</i>';row.appendChild(btn);bar.remove();
 pillHead('Arcade machines · Pinball machines');onlyKinds()}
if(v==='B'){bar.setAttribute('style','display:flex'+I+'gap:8px'+I+'overflow-x:auto'+I+'padding:4px 0 10px'+I+'margin:0'+I+'background:none'+I+'border:0'+I);
 bar.innerHTML=names.map(n=>'<span style="'+pill.replace(/44px/,'36px').replace('22px','18px')+'flex:none'+I+'padding:0 10px 0 14px'+I+'border-color:rgba(45,212,191,.55)'+I+'background:rgba(45,212,191,.10)'+I+'color:#BDEFE7'+I+'font-size:13px'+I+'">'+n+'<b style="font-weight:600;opacity:.75;margin-left:2px">✕</b></span>').join('')+'<span style="'+pill.replace(/44px/,'36px').replace('22px','18px')+'flex:none'+I+'font-size:13px'+I+'padding:0 14px'+I+'">'+IC+' Markets</span>';
 textHead('In 2 markets');onlyKinds()}
if(v==='C'){lab.setAttribute('style','position:relative'+I+'padding-right:150px'+I);const b2=document.createElement('span');b2.setAttribute('style','position:absolute'+I+'right:6px'+I+'top:50%'+I+'transform:translateY(-50%)'+I+'display:inline-flex'+I+'align-items:center'+I+'gap:7px'+I+'height:34px'+I+'padding:0 12px'+I+'border-radius:17px'+I+'background:rgba(255,255,255,.10)'+I+'color:#E8EDF7'+I+'font:600 13px Inter,sans-serif'+I);
 b2.innerHTML=IC+'Arcade +1<i style="font-style:normal;opacity:.6;font-size:10px">▾</i>';lab.appendChild(b2);bar.remove();pillHead('2 markets');onlyKinds()}
if(v==='D'){bar.setAttribute('style','display:block'+I+'margin:4px 0 8px'+I+'background:none'+I+'border:0'+I+'padding:0'+I);btn.setAttribute('style',pill+'width:100%'+I+'justify-content:flex-start'+I);
 btn.innerHTML=IC+'<span style="flex:1;text-align:left;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">Arcade machines, Pinball machines</span><i style="font-style:normal;opacity:.6;font-size:11px">▾</i>';textHead('Markets');onlyKinds()}
}"""
def sheet(items,out,cols=4):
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
    for v in ['now','A','B','C','D']:
        ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#coll-mystuff');pg.wait_for_timeout(3000)
        pg.evaluate("document.querySelector('[data-additem]').click()");pg.wait_for_timeout(1500)
        pg.evaluate("document.querySelector('[data-admk]').click()");pg.wait_for_timeout(600)
        pg.evaluate("()=>{[...document.querySelectorAll('#intm [data-c]')].filter(x=>/Arcade machines|Pinball machines/.test(x.textContent)).forEach(b=>b.click())}");pg.wait_for_timeout(200)
        pg.evaluate("document.querySelector('#intm [data-go]').click()");pg.wait_for_timeout(900)
        if v!='now':pg.evaluate(JS,[v,IC]);pg.wait_for_timeout(300)
        r=pg.evaluate("()=>document.querySelector('#intm .sheet').getBoundingClientRect().top")
        pg.screenshot(path=OUT+f'addmk-{v}.png',clip={'x':0,'y':r,'width':390,'height':470});ctx.close()
sheet([('Now','tools/mock/dec23/addmk-now.png'),('A  beside search','tools/mock/dec23/addmk-A.png'),('B  chips you can ✕','tools/mock/dec23/addmk-B.png'),('C  inside search','tools/mock/dec23/addmk-C.png'),('D  full-width field','tools/mock/dec23/addmk-D.png')],OUT+'addmk.png',5)
