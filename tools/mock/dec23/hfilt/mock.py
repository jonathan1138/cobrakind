# Mock (JD, Dec 23 20:01): Holdings Filters pop-up cleaned up. Real page, the pop-up's content replaced in place.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw,ImageFont
OUT='tools/mock/dec23/hfilt/'
JS=r"""([light])=>{const pop=document.querySelector('.pftpop, .pfall2 .bmmkpop, .pfall2 [role=dialog]');if(!pop)return 'nopop';
const C=light?{tx:'#0E1524',mu:'rgba(14,21,36,.58)',ln:'rgba(14,21,36,.10)',trk:'rgba(14,21,36,.07)',on:'#FFFFFF',onb:'0 1px 3px rgba(0,0,0,.18)',go:'#0E1524',got:'#FFFFFF',chk:'#0E1524'}
 :{tx:'#FFFFFF',mu:'rgba(255,255,255,.58)',ln:'rgba(255,255,255,.10)',trk:'rgba(255,255,255,.08)',on:'#3A4766',onb:'0 1px 3px rgba(0,0,0,.4)',go:'#FFFFFF',got:'#0E1524',chk:'#FFFFFF'};
const seg=(lab,opts,on)=>`<div style="display:flex;align-items:center;justify-content:space-between;gap:16px;padding:10px 0;border-bottom:1px solid ${C.ln}"><span style="font:600 14px Inter;color:${C.tx}">${lab}</span><span style="display:inline-flex;padding:3px;border-radius:10px;background:${C.trk}">${opts.map((o,i)=>`<span style="padding:6px 12px;border-radius:8px;font:${i===on?600:500} 13px Inter;color:${i===on?C.tx:C.mu};${i===on?`background:${C.on};box-shadow:${C.onb}`:''};white-space:nowrap">${o[0]} <i style="font-style:normal;opacity:.6">${o[1]}</i></span>`).join('')}</span></div>`;
const M=[['Retro video games',19,1],['Arcade machines',4,1],['Cars and trucks',4,0],['Phones',4,0],['Pokémon cards',3,0],['Pinball',2,0],['Funko',1,0],['Modern video games',1,0],['Other markets',4,0]];
const box=on=>`<span style="flex:none;width:18px;height:18px;border-radius:5px;display:grid;place-items:center;${on?`background:${C.chk};color:${light?'#fff':'#0E1524'}`:`box-shadow:inset 0 0 0 1.5px ${C.mu}`}">${on?'<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>':''}</span>`;
pop.innerHTML=`<div style="width:440px;max-width:100%;font-family:Inter;color:${C.tx}">
<div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px"><b style="font:700 16px Inter">Filter Holdings</b><span style="font:500 13px Inter;color:${C.mu}">42 items</span></div>
${seg('Showing',[['All',42],['Public',35],['Private',7]],0)}
${seg('Basket',[['All',42],['In a basket',17],['Not in one',25]],0)}
${seg('Price paid',[['All',42],['Set',28],['Not set',14]],2)}
<div style="padding:12px 0 4px"><div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:8px"><span style="font:600 14px Inter">Markets</span><span style="font:500 12.5px Inter;color:${C.mu}">2 of 9 picked</span></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:2px 18px">${M.map(m=>`<span style="display:flex;align-items:center;gap:9px;padding:6px 0;font:500 13.5px Inter">${box(m[2])}<span style="flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${m[0]}</span><i style="font-style:normal;color:${C.mu};font-size:12.5px">${m[1]}</i></span>`).join('')}</div></div>
<div style="display:flex;align-items:center;justify-content:space-between;margin-top:12px;padding-top:12px;border-top:1px solid ${C.ln}"><span style="font:600 14px Inter;text-decoration:underline;text-underline-offset:3px">Clear all</span><span style="padding:10px 20px;border-radius:20px;background:${C.go};color:${C.got};font:700 14px Inter">Show 6 items</span></div></div>`;return 'ok'}"""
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
    for light in (True,False):
        ctx,pg,errs=page(b,False,light,SEED+';'+IMG+W);pg.set_viewport_size({'width':1300,'height':900});pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(2500)
        e=pg.query_selector('.pfall2 .pfh');e.scroll_into_view_if_needed();pg.evaluate("scrollBy(0,-40)");pg.wait_for_timeout(300)
        pg.evaluate("document.querySelector('[data-pftdd]').click()");pg.wait_for_timeout(600)
        L='l' if light else 'd'
        pg.screenshot(path=OUT+f'now-{L}.png')
        print(pg.evaluate(JS,[light]))
        pg.wait_for_timeout(300);pg.screenshot(path=OUT+f'mock-{L}.png');ctx.close()
sheet([('Now · light',OUT+'now-l.png'),('Mock · light',OUT+'mock-l.png'),('Now · dark',OUT+'now-d.png'),('Mock · dark',OUT+'mock-d.png')],OUT+'filters.png',2)
