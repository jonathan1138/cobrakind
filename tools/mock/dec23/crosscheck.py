# Mock (JD, Dec 23 18:00): "check the board first" — one sheet shown only when a new want would cross the board.
# Buyer typed a want at $265 for Super Mario 64 (CIB); three sellers are already at or under it.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw,ImageFont
OUT='tools/mock/dec23/crosscheck/'
JS=r"""([light,phone,state])=>{
const C=light?{sh:'#FFFFFF',tx:'#0E1524',mu:'rgba(14,21,36,.62)',ln:'rgba(14,21,36,.10)',row:'#F7F4EC',buy:'#7e4100',buyt:'#fff',sell:'#004c5d',chip:'rgba(14,21,36,.06)',chipb:'rgba(14,21,36,.16)',ok:'#0B7A3B',dim:'rgba(10,16,30,.38)'}
          :{sh:'#1B2540',tx:'#FFFFFF',mu:'rgba(255,255,255,.62)',ln:'rgba(255,255,255,.10)',row:'#232F50',buy:'#F5B82E',buyt:'#1A1205',sell:'#67E8F9',chip:'rgba(255,255,255,.06)',chipb:'rgba(255,255,255,.18)',ok:'#4ADE80',dim:'rgba(4,8,18,.55)'};
const sv=document.querySelector('#app .drwov svg');const art=sv?sv.outerHTML.replace('<svg','<svg preserveAspectRatio="xMidYMid slice" style="width:100%;height:100%;display:block"'):'';
const S=[['Tom W.','37 mi','★3','Complete in box','Priced to sell, can deliver nearby',228,4],['Raj D.','40 mi','★4','Complete in box','Box has light shelf wear',260,6],['Sam T.','58 mi','★1','Complete in box','From my collection',245,2]].sort((a,b)=>a[5]-b[5]);
const ov=document.createElement('div');ov.setAttribute('style',`position:fixed;inset:0;z-index:9999;background:${C.dim};backdrop-filter:blur(3px);-webkit-backdrop-filter:blur(3px);display:flex;${phone?'align-items:flex-end':'align-items:center;justify-content:center'};font-family:Inter,sans-serif;color:${C.tx}`);
const pill=(t,on)=>`<span style="display:inline-flex;align-items:center;height:32px;padding:0 13px;border-radius:16px;font:500 13px Inter;background:${on?C.chipb:C.chip};box-shadow:inset 0 0 0 1px ${C.chipb}">${t}</span>`;
const thumb=(n,sz)=>`<span style="position:relative;display:block;flex:none;width:${sz}px;min-width:${sz}px;height:${sz}px;border-radius:10px;overflow:hidden;background:#000">${art}${n?`<b style="position:absolute;right:3px;bottom:3px;font:600 10px Inter;background:rgba(0,0,0,.65);color:#fff;border-radius:6px;padding:1px 5px">${n}</b>`:''}</span>`;
const pick=`display:inline-flex;align-items:center;justify-content:center;height:36px;padding:0 14px;border-radius:18px;border:0;background:transparent;box-shadow:inset 0 0 0 1.5px ${C.buy};color:${C.buy};font:700 14px Inter;white-space:nowrap`;
const head=`<h2 style="margin:4px 0 14px;font:700 ${phone?18:20}px/1.3 Inter;${phone?'':'padding-right:40px'}">3 sellers are already listed better than the price you asked for, check them out:</h2>`;
const go=`display:inline-flex;align-items:center;justify-content:center;height:40px;padding:0 14px;border-radius:20px;border:0;background:${C.buy};color:${C.buyt};font:700 14px/1.1 Inter;text-align:center`;
const mine=phone?`<div style="display:flex;align-items:center;gap:12px;padding:16px 14px;border-radius:16px;background:${C.row};box-shadow:inset 0 0 0 1.5px ${C.buy},0 6px 22px ${light?'rgba(126,65,0,.14)':'rgba(245,184,46,.12)'}">${thumb('',58)}
 <div style="flex:1;min-width:0"><b style="font:700 17px Inter;color:${C.buy}">$265</b>
 <div style="font:600 13.5px Inter;margin-top:2px">JD <span style="font-weight:400;color:${C.mu}">· you · Milwaukee</span></div>
 <div style="font:400 12.5px Inter;color:${C.mu};white-space:nowrap;overflow:hidden;text-overflow:ellipsis">Complete in box · Cash, can meet</div></div>
 <button style="${go};width:96px;height:46px;border-radius:23px">Just post my want</button></div>`
:`<table style="width:100%;table-layout:fixed;border-collapse:separate;border-spacing:0;border-radius:12px;box-shadow:0 6px 22px ${light?'rgba(126,65,0,.14)':'rgba(245,184,46,.12)'}"><colgroup><col style="width:72px"><col style="width:100px"><col><col style="width:92px"><col style="width:178px"></colgroup><tr style="background:${C.row}">
 <td style="padding:16px 12px;border-radius:12px 0 0 12px;width:60px;box-shadow:inset 1.5px 1.5px 0 0 ${C.buy},inset 0 -1.5px 0 0 ${C.buy}">${thumb('',52)}</td>
 <td style="padding:16px 12px;box-shadow:inset 0 1.5px 0 0 ${C.buy},inset 0 -1.5px 0 0 ${C.buy}"><b style="font:600 14px Inter">JD</b><div style="font:400 12.5px Inter;color:${C.mu}">You</div></td>
 <td style="padding:16px 12px;font:400 13px Inter;box-shadow:inset 0 1.5px 0 0 ${C.buy},inset 0 -1.5px 0 0 ${C.buy}"><div>Complete in box</div><div style="color:${C.mu};font-size:12.5px">Cash, can meet</div></td>
 <td style="padding:16px 12px;white-space:nowrap;box-shadow:inset 0 1.5px 0 0 ${C.buy},inset 0 -1.5px 0 0 ${C.buy}"><b style="font:700 17px Inter;color:${C.buy}">$265</b><div style="font:500 12px Inter;color:${C.mu}">Your price</div></td>
 <td style="padding:16px 12px;border-radius:0 12px 12px 0;text-align:right;width:150px;box-shadow:inset -1.5px 1.5px 0 0 ${C.buy},inset 0 -1.5px 0 0 ${C.buy}"><button style="${go};white-space:nowrap">Just post my want</button></td></tr></table>`;
const foot=`<div style="margin-top:22px;padding-top:22px;border-top:1px solid ${C.ln}">
<p style="margin:0 0 12px;font:600 13.5px Inter">None of these are what I want because: <span style="font-weight:400;color:${C.mu}">(Optional)</span></p>
<div style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:28px">${pill('Condition isn’t right')}${pill('Too far',true)}${pill('Photos aren’t good')}${pill('The seller')}${pill('Other')}</div>
<p style="margin:0 0 10px;font:600 13.5px Inter">Your want:</p>${mine}
<p style="margin:12px 0 0;text-align:center;font:400 12px Inter;color:${C.mu}">It shows on the board as “passed on 3 lower”.</p></div>`;
let body;
if(phone){
 body=S.map(s=>`<div style="display:flex;align-items:center;gap:12px;padding:10px;border-radius:14px;background:${C.row};margin-bottom:8px">${thumb(s[6],58)}
 <div style="flex:1;min-width:0"><div style="display:flex;justify-content:space-between;align-items:baseline"><b style="font:700 17px Inter;color:${C.sell}">$${s[5]}</b><span style="font:600 12px Inter;color:${C.ok}">Save $${265-s[5]}</span></div>
 <div style="font:600 13.5px Inter;margin-top:2px">${s[0]} <span style="font-weight:400;color:${C.mu}">· ${s[1]} · ${s[2]}</span></div>
 <div style="font:400 12.5px Inter;color:${C.mu};white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${s[3]} · ${s[4]}</div></div>
 <button style="${pick}">This one</button></div>`).join('');
}else{
 const th=t=>`<th style="text-align:left;font:600 11px Inter;letter-spacing:.06em;text-transform:uppercase;color:${C.mu};padding:0 10px 8px">${t}</th>`;
 body=`<table style="width:100%;table-layout:fixed;border-collapse:separate;border-spacing:0 6px"><colgroup><col style="width:72px"><col style="width:100px"><col><col style="width:92px"><col style="width:178px"></colgroup><tr>${th('Copy')}${th('Seller')}${th('Condition')}${th('Price')}${th('')}</tr>`+S.map(s=>`<tr style="background:${C.row}">
 <td style="padding:8px 10px;border-radius:12px 0 0 12px;width:60px">${thumb(s[6],52)}</td>
 <td style="padding:8px 10px"><b style="font:600 14px Inter">${s[0]}</b><div style="font:400 12.5px Inter;color:${C.mu}">${s[1]} · ${s[2]}</div></td>
 <td style="padding:8px 10px;font:400 13px Inter"><div>${s[3]}</div><div style="color:${C.mu};font-size:12.5px">${s[4]}</div></td>
 <td style="padding:8px 10px;white-space:nowrap"><b style="font:700 17px Inter;color:${C.sell}">$${s[5]}</b><div style="font:600 12px Inter;color:${C.ok}">Save $${265-s[5]}</div></td>
 <td style="padding:8px 10px;border-radius:0 12px 12px 0;text-align:right"><button style="${pick}">This one</button></td></tr>`).join('')+`</table>`;
}
let inner=head+body+foot;
if(state==='sent'){inner=`<div style="text-align:center;padding:6px 4px 2px">
<div style="width:56px;height:56px;margin:4px auto 12px;border-radius:28px;display:grid;place-items:center;background:${C.chip};box-shadow:inset 0 0 0 1.5px ${C.ok}"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="${C.ok}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div>
<h2 style="margin:0 0 6px;font:700 20px Inter">Request sent to Tom W.</h2>
<p style="margin:0 0 16px;font:400 14px/1.45 Inter;color:${C.mu}">You asked for his copy at <b style="color:${C.tx}">$228</b>, $37 under your price.</p></div>
<div style="display:flex;gap:12px;align-items:center;padding:12px;border-radius:14px;background:${C.row}">${thumb(4,52)}<div style="flex:1"><b style="font:600 14px Inter">Your want at $265 is on hold</b><div style="font:400 12.5px/1.4 Inter;color:${C.mu}">It isn’t posted yet. If Tom passes or doesn’t answer in 24 hours, we’ll bring back the other 2 sellers.</div></div></div>
<button style="width:100%;height:50px;margin-top:16px;border-radius:25px;border:0;background:${C.buy};color:${C.buyt};font:700 16px Inter">Open the chat with Tom</button>
<button style="width:100%;height:44px;margin-top:8px;border-radius:22px;border:0;background:transparent;color:${C.mu};font:600 14px Inter">Done</button>`}
const sh=document.createElement('div');
sh.setAttribute('style',phone?`width:100%;box-sizing:border-box;background:${C.sh};border-radius:24px 24px 0 0;padding:10px 16px 26px;box-shadow:0 -10px 40px rgba(0,0,0,.35)`
 :`width:680px;box-sizing:border-box;background:${C.sh};border-radius:22px;padding:22px 24px 22px;box-shadow:0 0 0 1px ${C.ln},0 24px 70px rgba(0,0,0,.4);position:relative`);
sh.innerHTML=(phone?`<div style="width:40px;height:5px;border-radius:3px;background:${C.chipb};margin:0 auto 14px"></div>`:`<span style="position:absolute;right:16px;top:14px;width:32px;height:32px;border-radius:16px;display:grid;place-items:center;background:${C.chip};color:${C.mu};font:400 18px Inter">✕</span>`)+inner;
ov.appendChild(sh);document.body.appendChild(ov)}"""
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
    for phone in (True,False):
        for light in (False,True):
            for state in (('pick','sent') if phone else ('pick',)):
                ctx,pg,errs=page(b,phone,light,SEED+';'+IMG+W)
                if not phone: pg.set_viewport_size({'width':1100,'height':900})
                pg.goto(BASE+'#g-n64-413');pg.wait_for_timeout(3500)
                pg.evaluate(JS,[light,phone,state]);pg.wait_for_timeout(500)
                pg.screenshot(path=OUT+f"{'p' if phone else 'd'}-{'l' if light else 'd'}-{state}.png");ctx.close()
sheet([('Phone · dark',OUT+'p-d-pick.png'),('Phone · light',OUT+'p-l-pick.png'),('After "This one" · dark',OUT+'p-d-sent.png'),('After "This one" · light',OUT+'p-l-sent.png')],OUT+'phone.png',4)
sheet([('Desktop · dark',OUT+'d-d-pick.png'),('Desktop · light',OUT+'d-l-pick.png')],OUT+'desktop.png',2)
