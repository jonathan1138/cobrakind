exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image,ImageDraw,ImageFont
T="html body .toast:is(#zz#zz#zz#zz#zz,div)"
TO="html body .toast.on:is(#zz#zz#zz#zz#zz,div)"
def CK(bg,fg):
    return T+"::before{content:'';display:inline-block;flex:none;width:22px;height:22px;margin-right:10px;border-radius:50%;background:"+bg+" url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 22 22'%3E%3Cpath d='M6 11.5l3.4 3.3L16.5 7.5' fill='none' stroke='"+fg+"' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E\") center/22px no-repeat}"
R="left:auto!important;right:auto!important;top:auto!important;bottom:auto!important;width:auto!important;max-width:none!important;transform:none!important;display:flex!important;align-items:center;justify-content:center;box-sizing:border-box;"
V=[
 ('A Header turns green',T+"{"+R+"left:0!important;right:0!important;top:0!important;height:var(--ckhd,56px)!important;background:#4ADE80!important;color:#06210f!important;border-radius:0!important;padding:0 16px!important;font:700 15px Inter,sans-serif!important;z-index:9999!important;transform:translateY(-100%)!important;transition:transform .22s!important}"+TO+"{transform:none!important}"+CK('%2306210f'.replace('%23','#'),'%234ADE80')),
 ('B Header turns gold',T+"{"+R+"left:0!important;right:0!important;top:0!important;height:var(--ckhd,56px)!important;background:#F5B82E!important;color:#14110a!important;border-radius:0!important;padding:0 16px!important;font:700 15px Inter,sans-serif!important;z-index:9999!important}"+CK('#14110a','%23F5B82E')),
 ('C Big centre badge',T+"{"+R+"left:50%!important;top:42%!important;transform:translate(-50%,-50%) scale(.92)!important;flex-direction:column;gap:10px;width:220px!important;padding:22px 18px!important;border-radius:22px!important;background:rgba(10,14,24,.86)!important;-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);color:#fff!important;font:600 15px Inter,sans-serif!important;text-align:center;box-shadow:0 20px 50px rgba(0,0,0,.6),0 0 0 1px rgba(255,255,255,.14)!important;white-space:normal}"+TO+"{transform:translate(-50%,-50%)!important}"+T+"::before{content:'';width:54px;height:54px;border-radius:50%;background:#4ADE80 url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 54 54'%3E%3Cpath d='M16 28l7.5 7.5L38.5 19' fill='none' stroke='%2306210f' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E\") center/54px no-repeat}"),
 ('D Tab bar turns green',T+"{"+R+"left:0!important;right:0!important;bottom:0!important;height:calc(var(--cktb,64px) + env(safe-area-inset-bottom))!important;padding:0 16px env(safe-area-inset-bottom)!important;background:#4ADE80!important;color:#06210f!important;border-radius:0!important;font:700 15px Inter,sans-serif!important;z-index:9999!important}"+CK('#06210f','%234ADE80')),
 ('E Solid green pill on header',T+"{"+R+"left:50%!important;top:8px!important;transform:translate(-50%,-14px)!important;max-width:calc(100% - 24px)!important;height:calc(var(--ckhd,56px) - 16px)!important;padding:0 18px 0 12px!important;border-radius:999px!important;background:#4ADE80!important;color:#06210f!important;font:700 14.5px Inter,sans-serif!important;white-space:nowrap;box-shadow:0 10px 30px rgba(0,0,0,.55)!important;z-index:9999!important}"+TO+"{transform:translate(-50%,0)!important}"+CK('#06210f','%234ADE80')),
 ('F Bright snackbar + timer line',T+"{"+R+"justify-content:flex-start!important;left:12px!important;right:12px!important;bottom:calc(var(--cktb,64px) + 10px + env(safe-area-inset-bottom))!important;padding:15px 16px!important;border-radius:14px!important;background:#4ADE80!important;color:#06210f!important;font:700 14.5px Inter,sans-serif!important;box-shadow:0 12px 32px rgba(0,0,0,.55)!important;overflow:hidden;z-index:9999!important}"+T+"::after{content:'';position:absolute;left:0;bottom:0;height:3px;width:62%;background:rgba(6,33,15,.45)}"+CK('#06210f','%234ADE80')),
]
MSG='Marked Public. It shows to the community'
out=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#basket-mystuff',3000)
    tb=pg.evaluate("()=>{const t=document.getElementById('tabbar').getBoundingClientRect();return t.height}")
    pg.evaluate("h=>document.documentElement.style.setProperty('--cktb',h+'px')",tb)
    for k,(n,c) in enumerate(V):
        pg.evaluate("c=>{let s=document.getElementById('mkr');if(!s){s=document.createElement('style');s.id='mkr';document.head.appendChild(s)}s.textContent=c}",c)
        pg.evaluate("m=>toast(m)",MSG);pg.wait_for_timeout(500)
        p=f'/tmp/ks/tb_{k}.png';pg.screenshot(path=p);out.append((n,p))
    print(errs);ctx.close();b.close()
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19)
W1,H1=390,844;cols=3;rows=2
S=Image.new('RGB',(cols*(W1+20)+20,rows*(H1+60)+10),(250,250,250));d=ImageDraw.Draw(S)
for k,(n,p) in enumerate(out):x=20+(k%cols)*(W1+20);y=10+(k//cols)*(H1+60);d.text((x,y+8),n,fill='black',font=F);S.paste(Image.open(p).resize((W1,H1)),(x,y+45))
S.save('mock2.png');print(S.size)
