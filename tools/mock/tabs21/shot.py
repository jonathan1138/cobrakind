exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
import urllib.parse
T="html body #app .mptabs:is(#zz#zz#zz#zz,div)";P="html body #app .mptabs>.pill:is(#zz#zz#zz#zz,button)";PO="html body #app .mptabs>.pill.on:is(#zz#zz#zz#zz,button)"
RESET=T+"{border:0!important;box-shadow:none!important;height:auto!important;max-height:none!important;min-height:0!important;overflow-y:hidden}"+T+"::before,"+T+"::after,"+P+"::after,"+P+"::before{display:none!important}"
ICON={'rec':'<circle cx="12" cy="12" r="8"/><path d="M12 7.5V12l3 2"/>','act':'<path d="M5 19V11M10 19V6M15 19v-5M20 19V9"/>','st':'<path d="M3.5 16l5-5 4 3.5 7-7.5"/><path d="M15 7h4.5v4.5"/>','lots':'<rect x="4" y="9" width="16" height="11" rx="2"/><path d="M7 6h10M9.5 3.5h5"/>','rv':'<path d="M12 4l2.4 5 5.4.6-4 3.7 1.1 5.3L12 16l-4.9 2.6 1.1-5.3-4-3.7 5.4-.6z"/>','top':'<path d="M7 4h10v4a5 5 0 0 1-10 0z"/><path d="M12 13v4M8.5 20h7M7 6H4.5a2.5 2.5 0 0 0 2.5 3M17 6h2.5a2.5 2.5 0 0 1-2.5 3"/>'}
def ic(k):
    sv="<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='1.9' stroke-linecap='round' stroke-linejoin='round'>"+ICON[k]+"</svg>"
    return "url(\"data:image/svg+xml,"+urllib.parse.quote(sv)+"\")"
ICSS=''.join(f"html body #app .mptabs>.pill[data-mpt={k}]::before{{-webkit-mask:{ic(k)} center/contain no-repeat;mask:{ic(k)} center/contain no-repeat}}" for k in ICON)
V=[('1 Now: underline',''),
 ('2 Segmented track',RESET+T+"{display:flex!important;gap:2px!important;padding:3px!important;border-radius:12px!important;background:rgba(255,255,255,.05)!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.1)!important;margin:6px 12px 10px!important;width:auto!important;overflow-x:auto}"+P+"{flex:1 0 auto;height:32px!important;min-height:32px!important;padding:0 10px!important;border:0!important;border-radius:9px!important;background:none!important;font:500 12.5px Inter,sans-serif!important;color:#9aa6bd!important}"+PO+"{background:#2d3b58!important;color:#fff!important;box-shadow:0 1px 3px rgba(0,0,0,.45)!important}"),
 ('3 Chips, active gold',RESET+T+"{display:flex!important;gap:8px!important;padding:2px 14px 10px!important;overflow-x:auto}"+P+"{flex:none;height:32px!important;min-height:32px!important;padding:0 13px!important;border-radius:999px!important;background:none!important;border:1px solid rgba(255,255,255,.18)!important;font:500 12.5px Inter,sans-serif!important;color:#c9d1e0!important}"+PO+"{background:#F5B82E!important;border-color:#F5B82E!important;color:#14110a!important;font-weight:600!important}"),
 ('4 Icons over labels',RESET+ICSS+T+"{display:grid!important;grid-template-columns:repeat(6,1fr)!important;gap:0!important;padding:4px 6px 8px!important;width:auto!important}"+P+"{display:flex!important;flex-direction:column;align-items:center;gap:4px;height:auto!important;min-height:0!important;padding:6px 0!important;border:0!important;background:none!important;font:500 11px Inter,sans-serif!important;color:#8e9ab2!important;border-radius:10px!important}"+P+"::before{content:''!important;display:block!important;width:20px;height:20px;background:currentColor}"+PO+"{color:#F5B82E!important;background:rgba(245,184,46,.08)!important}"),
 ('5 White pill like List / Preview',RESET+T+"{display:flex!important;gap:0!important;padding:3px!important;border-radius:999px!important;background:transparent!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.18)!important;margin:6px 12px 10px!important;width:auto!important;overflow-x:auto}"+P+"{flex:1 0 auto;height:30px!important;min-height:30px!important;padding:0 10px!important;border:0!important;border-radius:999px!important;background:none!important;font:500 12.5px Inter,sans-serif!important;color:#c9d1e0!important}"+PO+"{background:#fff!important;color:#0e1524!important;font-weight:600!important}"),
 ('6 Title picker + dots',RESET+T+"{display:flex!important;justify-content:center!important;padding:4px 0 20px!important;position:relative;overflow:visible!important}"+P+":not(.on){display:none!important}"+PO+"{height:auto!important;min-height:0!important;background:none!important;border:0!important;font:600 18px Inter,sans-serif!important;color:#fff!important;padding:4px 30px 4px 14px!important;border-radius:10px!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.16)!important;position:relative}"+PO+"::after{content:''!important;display:block!important;position:absolute;right:11px;top:50%;width:7px;height:7px;border-right:2px solid #F5B82E;border-bottom:2px solid #F5B82E;transform:translateY(-70%) rotate(45deg)}"+T+"::after{content:''!important;display:block!important;position:absolute;bottom:5px;left:calc(50% - 33px);width:6px;height:6px;border-radius:50%;background:rgba(255,255,255,.3);box-shadow:12px 0 0 rgba(255,255,255,.3),24px 0 0 #F5B82E,36px 0 0 rgba(255,255,255,.3),48px 0 0 rgba(255,255,255,.3),60px 0 0 rgba(255,255,255,.3)}"),
]
out=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#games',4000)
    pg.evaluate("()=>{const t=[...document.querySelectorAll('.mptabs .pill')].find(x=>/Trends/.test(x.textContent));t&&t.click()}");pg.wait_for_timeout(1200)
    for k,(n,c) in enumerate(V):
        pg.evaluate("c=>{let s=document.getElementById('mkr');if(!s){s=document.createElement('style');s.id='mkr';document.head.appendChild(s)}s.textContent=c}",c);pg.wait_for_timeout(250)
        y=pg.evaluate("()=>{const t=document.querySelector('.mptabs');return t.getBoundingClientRect().top+scrollY}")
        pg.evaluate("y=>scrollTo(0,y-120)",y);pg.wait_for_timeout(300)
        ty=pg.evaluate("()=>document.querySelector('.mptabs').getBoundingClientRect().top")
        p=f'/tmp/ks/tb{k}.png';pg.screenshot(path=p,clip={'x':0,'y':max(0,ty-40),'width':390,'height':330});out.append((n,p))
    print(errs);ctx.close();b.close()
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19)
W1,H1=390,330;cols=2;rows=3
S=Image.new('RGB',(cols*(W1+20)+20,rows*(H1+50)+10),(250,250,250));d=ImageDraw.Draw(S)
for k,(n,p) in enumerate(out):x=20+(k%cols)*(W1+20);y=10+(k//cols)*(H1+50);d.text((x,y+6),n,fill='black',font=F);S.paste(Image.open(p).resize((W1,H1)),(x,y+38))
S.save('mock.png');print(S.size)
