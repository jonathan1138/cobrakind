# Dec 26 10:20: what a picture shows while it loads (moving mockup, light and dark). Sample pictures are cut from JD's own recording. The app is not changed
import base64,io
from PIL import Image
k=1260/430;R=lambda f:Image.open(f'/tmp/vid/{f}.png').convert('RGB')
def cut(f,b,off=(0,0),raw=0):
    b=[v if raw else v*k for v in b];i=R(f).crop((int(b[0]),int(b[1]+(0 if raw else 380)),int(b[2]),int(b[3]+(0 if raw else 380)))).point(lambda v:min(255,int(v*1.55)));i.thumbnail((420,420));o=io.BytesIO();i.save(o,'JPEG',quality=82);return 'data:image/jpeg;base64,'+base64.b64encode(o.getvalue()).decode()
IT=cut('item',(76,71,169,202));DR=cut('draw',(86,64,202,209));G=[cut('grid',(154,260,276,327)),cut('grid',(292,260,413,327)),cut('grid',(447,1737,806,1950),raw=1)]
O=[('now','Now','The drawing shows first, then flips to the photo and the text jumps'),('a','1. Soft sweep','A grey tile with a slow light passing across'),('b','2. Quiet pulse','A grey tile that gently breathes'),('c','3. Pulse with a picture icon','The same, with a small picture icon in the middle'),('d','4. Small spinner','A grey tile with a thin turning ring'),('e','5. Blurred color','The item’s own colors, blurred, then the photo comes into focus')]
IC='<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="8.5" cy="9.5" r="1.6"/><path d="M4 17l5-5 4 4 3-3 4 4"/></svg>'
def ph(t,src,cls=''):
    return f'<span class="ph {cls} {t}" >'+(f'<img class="dr" src="{DR}">' if t=='now' else f'<i class="ld">{IC if t=="c" else "<b class=sp></b>" if t=="d" else f"<img src={chr(34)}{src}{chr(34)}>" if t=="e" else ""}</i>')+f'<img class="re" src="{src}"></span>'
card=lambda o:f'''<section class="cd {o[0]}"><h2>{o[1]}</h2><p>{o[2]}</p><div class="hd">{ph(o[0],IT,'big')}<div class="tx"><b>Warlok</b><small>Viewed once</small><span>Williams, 1982. Early solid state, 4 players.</span><div class="ib"><i></i><i></i><i></i></div></div></div><div class="gr">{''.join(f"<div>{ph(o[0],g)}<b>{n}</b><small>Williams {y}</small></div>" for g,n,y in zip(G,('Warlok','Firepower II','Joust'),(1982,1983,1983)))}</div></section>'''
CSS='''*{box-sizing:border-box}body{margin:0;padding:16px;font-family:Inter,system-ui,-apple-system,sans-serif;background:var(--bg);color:var(--t1)}
:root{--bg:#F4F6F9;--s1:#FFFFFF;--s2:#EDF0F5;--s3:#E3E8EF;--ln:#DDE2EA;--t1:#0E1524;--t2:#4E576B;--t3:#6B7487}
:root[data-m=dark]{--bg:#0E1524;--s1:#151D2E;--s2:#1C2538;--s3:#2A354B;--ln:#2A354B;--t1:#E7E9EE;--t2:#9199AC;--t3:#65718B}
.top{display:flex;align-items:center;justify-content:space-between;gap:12px;max-width:1240px;margin:0 auto 14px}.top h1{font-size:18px;font-weight:600;margin:0}
.sw{display:flex;background:var(--s2);border-radius:999px;padding:3px;flex:none}.sw button{border:0;background:none;color:var(--t1);font:500 13px Inter,system-ui,sans-serif;padding:8px 14px;border-radius:999px;cursor:pointer}.sw button[aria-pressed=true]{background:var(--t1);color:var(--bg)}
.wrap{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px;max-width:1240px;margin:0 auto}
.cd{background:var(--s1);border-radius:18px;padding:16px;box-shadow:inset 0 0 0 1px var(--ln)}.cd h2{font-size:15px;font-weight:600;margin:0}.cd p{font-size:12.5px;color:var(--t2);margin:3px 0 14px;line-height:1.4;min-height:35px}
.hd{display:grid;grid-template-columns:47% 1fr;gap:14px;height:152px}.tx b{font-size:16px;font-weight:600;display:block}.tx small{color:var(--t2);font-size:11.5px;display:block;margin:3px 0}.tx span{font-size:12.5px;line-height:1.45;display:block}.ib{display:flex;gap:8px;margin-top:10px}.ib i{width:32px;height:32px;border-radius:50%;box-shadow:inset 0 0 0 1px var(--ln)}
.gr{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:14px}.gr b{font-size:12px;font-weight:600;display:block;margin-top:6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.gr small{font-size:11px;color:var(--t2)}
.ph{position:relative;display:block;overflow:hidden;border-radius:12px;aspect-ratio:9/10}.ph.big{aspect-ratio:auto;height:152px}
.ph .re{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;opacity:0;transition:opacity .28s ease}.on .ph .re{opacity:1}
.ld{position:absolute;inset:0;border-radius:inherit;background:var(--s2);display:flex;align-items:center;justify-content:center;transition:opacity .28s ease;overflow:hidden}.on .ld{opacity:0}
.ph.a .ld::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,transparent 30%,var(--s3) 50%,transparent 70%);animation:sw 1.5s ease-in-out infinite}@keyframes sw{from{transform:translateX(-100%)}to{transform:translateX(100%)}}
.ph.b .ld,.ph.c .ld{animation:pu 1.5s ease-in-out infinite}@keyframes pu{50%{background:var(--s3)}}
.ic{width:26px;height:26px;color:var(--t3);opacity:.75}.gr .ic{width:20px;height:20px}
.sp{width:22px;height:22px;border-radius:50%;border:2px solid var(--ln);border-top-color:var(--t3);animation:ro .9s linear infinite}.d .ld{background:var(--s2)}.gr .sp{width:17px;height:17px}@keyframes ro{to{transform:rotate(1turn)}}
.ph.e .ld img{position:absolute;inset:-20%;width:140%;height:140%;object-fit:cover;filter:blur(20px);opacity:.55}
.now .dr{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border-radius:8px}.cd.now .ph .re{transition:none}.cd.now.on .dr{display:none}.cd.now:not(.on) .hd{grid-template-columns:40% 1fr}
@media(prefers-reduced-motion:reduce){.ld,.ld::after,.sp{animation:none!important}}'''
HTML=f'''<!DOCTYPE html><html data-m="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Loading pictures</title><style>{CSS}</style></head><body><div class="top"><h1>While a picture loads</h1><div class="sw"><button data-b="light" aria-pressed="true">Light</button><button data-b="dark" aria-pressed="false">Dark</button></div></div><div class="wrap">{''.join(map(card,O))}</div>
<script>const C=[...document.querySelectorAll('.cd')];let on=false;const t=()=>{{on=!on;C.forEach(c=>c.classList.toggle('on',on));T=setTimeout(t,on?1700:2300)}};let T=setTimeout(t,2300);document.querySelectorAll('[data-b]').forEach(b=>b.onclick=()=>{{document.documentElement.dataset.m=b.dataset.b;document.querySelectorAll('[data-b]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)))}})</script></body></html>'''
open('/tmp/Picture loading ideas.html','w').write(HTML)
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);S=[]
    p=br.new_page(viewport={'width':1080,'height':900},device_scale_factor=1.5)
    for m in('light','dark'):
        p.goto('file:///tmp/Picture loading ideas.html');p.click(f'[data-b={m}]');p.wait_for_timeout(700);p.evaluate("clearTimeout(T)");p.screenshot(path=f'/tmp/vid/l_{m}.png',full_page=True)
        p.evaluate("document.querySelectorAll('.cd').forEach(c=>c.classList.add('on'))");p.wait_for_timeout(500);p.screenshot(path=f'/tmp/vid/o_{m}.png',full_page=True)
    q=br.new_page(viewport={'width':390,'height':844});q.goto('file:///tmp/Picture loading ideas.html');q.wait_for_timeout(500);q.screenshot(path='/tmp/vid/ph.png');print(q.evaluate("document.documentElement.scrollWidth"))
a=[Image.open(f'/tmp/vid/{n}_{m}.png').convert('RGB') for n,m in(('l','light'),('l','dark'))]
o=Image.new('RGB',(a[0].width,a[0].height*2));[o.paste(i,(0,j*i.height)) for j,i in enumerate(a)];o.save('/tmp/Picture loading ideas.png')
# the same as a video (JD 10:43: "there's no animation it just flips"; a phone with Reduce Motion on stops the page's own animations)
import subprocess,shutil,os
FCSS='''.ph.a .ld,.ph.b .ld,.ph.c .ld,.ph.d .ld{animation:none!important}.top .sw{display:none}body{padding:22px;width:720px}.wrap{grid-template-columns:repeat(2,1fr)!important}.cd p{min-height:0;height:52px;margin-bottom:8px}.cd h2{font-size:17px}.cd p{font-size:14px}.hd{gap:12px}
.ph.a .ld::after{animation:none!important}.sp{animation:none!important}.ph .re,.ld{transition:none!important}#st{font-size:15px;font-weight:600;color:var(--t2)}.bar{height:4px;border-radius:2px;background:var(--s3);margin:0 0 14px;overflow:hidden}.bar i{display:block;height:100%;background:var(--t2)}
:root{--base:#E3E8EF;--hi:#FFFFFF;--lo:#EDF0F5;--dk:#DDE2EA}:root[data-m=dark]{--base:#1C2538;--hi:#2A354B;--lo:#1C2538;--dk:#2A354B}'''
JS='''window.F=(t,L,H)=>{const f=Math.max(0,Math.min(1,(t-L)/.35)),load=t<L;document.getElementById('st').textContent=load?'Loading…':'Photo in';document.querySelector('.bar i').style.width=Math.min(100,t/L*100)+'%';
document.querySelectorAll('.cd').forEach(c=>{const now=c.classList.contains('now');c.classList.toggle('on',!load);c.querySelectorAll('.re').forEach(e=>e.style.opacity=now?(load?0:1):f);c.querySelectorAll('.ld').forEach(e=>e.style.opacity=1-f)});
const p=(1-Math.cos(t/1.5*2*Math.PI))/2,mix=`color-mix(in srgb,var(--dk) ${(p*100).toFixed(1)}%,var(--lo))`;document.querySelectorAll('.ph.b .ld,.ph.c .ld').forEach(e=>e.style.background=mix);
const x=(t/1.5%1)*220-110;document.querySelectorAll('.ph.a .ld').forEach(e=>{e.style.background=`linear-gradient(100deg,transparent ${x+15}%,var(--hi) ${x+50}%,transparent ${x+85}%),var(--base)`});
document.querySelectorAll('.sp').forEach(e=>e.style.transform=`rotate(${t/.9*360}deg)`);
document.querySelectorAll('.ph.e .ld img').forEach(e=>{e.style.filter=`blur(${20-14*f}px)`})}'''
def film(out='/tmp/Picture loading ideas.mp4',fps=30,L=4.2,H=2.0):
    pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(fps),'-c:v','mjpeg','-i','-','-vf','scale=trunc(iw/2)*2:trunc(ih/2)*2','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);p=br.new_page(viewport={'width':720,'height':1200},device_scale_factor=1.5);p.goto('file:///tmp/Picture loading ideas.html');p.evaluate("clearTimeout(T)");p.add_style_tag(content=FCSS)
        p.evaluate("()=>{document.querySelector('.top').insertAdjacentHTML('beforeend','<span id=st></span>');document.querySelector('.top').insertAdjacentHTML('afterend','<div class=bar><i></i></div>')}");p.evaluate(JS)
        h=p.evaluate("document.querySelector('.wrap').getBoundingClientRect().bottom+22");p.set_viewport_size({'width':720,'height':int(h)});n=0
        for m in('light','dark'):
            p.evaluate("m=>{document.documentElement.dataset.m=m}",m)
            for k in range(int((L+H)*fps)):
                p.evaluate(f"F({k/fps},{L},{H})");b=p.screenshot(type='jpeg',quality=90);pr.stdin.write(b)
                if k in(20,45,int(L*fps)+4,int(L*fps)+30):open(f'/tmp/vid/f_{m}_{k}.jpg','wb').write(b)
    pr.stdin.close();pr.wait()
film()
