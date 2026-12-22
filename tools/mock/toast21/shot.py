exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
T="html body .toast:is(#zz#zz#zz#zz#zz,div)"
TO="html body .toast.on:is(#zz#zz#zz#zz#zz,div)"
CK=T+"::before{content:'';display:inline-block;width:16px;height:16px;margin:0 8px -3px 0;border-radius:50%;background:#4ADE80 url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M4 8.5l2.6 2.5L12 5.5' fill='none' stroke='%230b1220' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E\") center/16px no-repeat}"
RESET="left:auto!important;right:auto!important;top:auto!important;bottom:auto!important;width:auto!important;max-width:calc(100% - 32px)!important;transform:none!important;"
V=[('1 Now: gold bar under header',''),
 ('2 Dark pill above tab bar',T+"{"+RESET+"left:50%!important;bottom:calc(84px + env(safe-area-inset-bottom))!important;transform:translate(-50%,8px)!important;background:#243150!important;color:#fff!important;border-radius:999px!important;padding:11px 16px!important;font:600 13.5px Inter,sans-serif!important;box-shadow:0 8px 24px rgba(0,0,0,.45),0 0 0 1px rgba(255,255,255,.12)!important;white-space:nowrap}"+TO+"{transform:translate(-50%,0)!important}"+CK),
 ('3 Island pill at top',T+"{"+RESET+"left:50%!important;top:calc(var(--ckhd,56px) + 8px)!important;transform:translate(-50%,-6px)!important;background:#05070c!important;color:#fff!important;border-radius:999px!important;padding:9px 15px!important;font:600 13px Inter,sans-serif!important;box-shadow:0 6px 20px rgba(0,0,0,.5)!important;white-space:nowrap}"+TO+"{transform:translate(-50%,0)!important}"+CK),
 ('4 Snackbar with gold edge',T+"{"+RESET+"left:12px!important;right:12px!important;max-width:none!important;bottom:calc(84px + env(safe-area-inset-bottom))!important;transform:translateY(8px)!important;background:#1b2540!important;color:#fff!important;border-radius:12px!important;padding:13px 14px 13px 16px!important;font:500 13.5px Inter,sans-serif!important;text-align:left!important;box-shadow:inset 4px 0 0 #F5B82E,0 8px 24px rgba(0,0,0,.45),0 0 0 1px rgba(255,255,255,.1)!important}"+TO+"{transform:none!important}"),
 ('5 Swaps into the header',"__HDR__"),
 ('6 Glass pill at top',T+"{"+RESET+"left:50%!important;top:calc(var(--ckhd,56px) + 10px)!important;transform:translate(-50%,-6px)!important;background:rgba(36,49,80,.72)!important;-webkit-backdrop-filter:blur(14px) saturate(1.4);backdrop-filter:blur(14px) saturate(1.4);color:#fff!important;border-radius:999px!important;padding:10px 16px!important;font:600 13px Inter,sans-serif!important;box-shadow:0 6px 20px rgba(0,0,0,.35),0 0 0 1px rgba(255,255,255,.16)!important;white-space:nowrap}"+TO+"{transform:translate(-50%,0)!important}"+CK)]
MSG='Marked Public. It shows to the community'
out=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#basket-mystuff',3000)
    hr=pg.evaluate("()=>{const e=[...document.querySelectorAll('header button,header .mkpick,header [class*=mk]')].find(x=>/Choose a market/.test(x.textContent));const r=(e||document.querySelector('header')).getBoundingClientRect();return [r.left,r.top,r.width,r.height]}")
    x,y,w,h=hr
    HDR=T+"{"+RESET+f"left:{x}px!important;top:{y}px!important;width:{w}px!important;height:{h}px!important;max-width:none!important;box-sizing:border-box;display:flex!important;align-items:center;justify-content:center;transform:none!important;background:#243150!important;color:#fff!important;border-radius:999px!important;padding:0 12px!important;font:600 12.5px Inter,sans-serif!important;box-shadow:0 0 0 1px rgba(74,222,128,.55)!important;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;z-index:60!important"+"}"+CK
    for k,(n,c) in enumerate(V):
        css=HDR if c=='__HDR__' else c
        pg.evaluate("c=>{let s=document.getElementById('mkr');if(!s){s=document.createElement('style');s.id='mkr';document.head.appendChild(s)}s.textContent=c}",css)
        pg.evaluate("m=>toast(m)",MSG if k!=4 else 'Marked Public');pg.wait_for_timeout(450)
        p=f'/tmp/ks/to_{k}.png';pg.screenshot(path=p);out.append((n,p))
    print(errs);ctx.close();b.close()
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19)
W1,H1=390,844;cols=3;rows=2
S=Image.new('RGB',(cols*(W1+20)+20,rows*(H1+60)+10),(250,250,250));d=ImageDraw.Draw(S)
for k,(n,p) in enumerate(out):x=20+(k%cols)*(W1+20);y=10+(k//cols)*(H1+60);d.text((x,y+8),n,fill='black',font=F);S.paste(Image.open(p).resize((W1,H1)),(x,y+45))
S.save('mock.png');print(S.size)
