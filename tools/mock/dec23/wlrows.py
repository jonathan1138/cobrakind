# (Dec 23) mock: phone watchlist row right side, options for a consistent "last" column. Real page, rows changed in place.
exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
import json
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26);F2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
watch=[{'ref':r,'c':1,'e':0,'at':i} for i,r in enumerate(['g:snes:1674','g:nes:334','g:snes:1671','g:snes:431','g:n64:42'])]
BASECSS="html body #app .wlrow>.wsx.wsx3:is(#a#a#a#a#a#a#a#a,span)>span{align-items:flex-end}"
V=[('Now','',''),
 ('A  Change on its own line under last',
  "html body #app .wlrow>.wsx.wsx3:is(#a#a#a#a#a#a#a#a,span)>.wsl>small{display:flex!important;flex-direction:column;align-items:flex-end;gap:1px}",
  "document.querySelectorAll('.wsl>small').forEach(s=>{const i=s.querySelector('i');s.textContent='last';if(i){i.style.marginTop='1px';s.appendChild(i)}})"),
 ('B  Labels only; change in a small chip beside the last price',
  "html body #app .wlrow>.wsx.wsx3:is(#a#a#a#a#a#a#a#a,span){grid-template-columns:52px 52px 92px!important}html body .wsl b .chg{font:700 10.5px Inter,sans-serif;margin-left:5px;padding:2px 5px;border-radius:6px;vertical-align:2px}html body .wsl b .chg.wup{background:rgba(22,128,60,.12)}html body .wsl b .chg.wdn{background:rgba(190,40,60,.12)}",
  "document.querySelectorAll('.wsl').forEach(c=>{const s=c.querySelector('small'),i=s.querySelector('i'),b=c.querySelector('b');s.textContent='last';if(i){i.classList.add('chg');i.textContent=i.textContent.replace(/[▲▼]/,m=>m);b.appendChild(i)}})"),
 ('C  Same label for all; change is a coloured arrow only',
  "",
  "document.querySelectorAll('.wsl>small').forEach(s=>{const i=s.querySelector('i');if(i)i.textContent=i.textContent.replace(/[0-9.]+%/,'').trim();s.textContent='last ';if(i)s.appendChild(i)})"),
 ('D  Last column is the change: price over a coloured %',
  "html body #app .wlrow>.wsx.wsx3:is(#a#a#a#a#a#a#a#a,span)>.wsl>small i{font-size:11.5px!important}",
  "document.querySelectorAll('.wsl>small').forEach(s=>{const i=s.querySelector('i');s.textContent='';if(i)s.appendChild(i);else s.textContent='last'});document.querySelectorAll('.wsx3').forEach(x=>{x.querySelector('.wsa small').textContent='want';x.querySelector('.wsb small').textContent='ask'})"),
]
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for n,css,js in V:
        ctx=b.new_context(viewport={'width':420,'height':912},is_mobile=True,has_touch=True,device_scale_factor=2);ctx.route('**/*',serve)
        ctx.add_init_script("try{localStorage.setItem('ck.theme','light');localStorage.setItem('ck-onb','skip')}catch(e){}"+SEED+';'+IMG+W+";try{localStorage.setItem('ck-watch',%s)}catch(e){}"%json.dumps(json.dumps(watch)))
        pg=ctx.new_page();pg.goto(BASE+'#watchlist');pg.wait_for_timeout(3000)
        if css:pg.add_style_tag(content=css)
        if js:pg.evaluate("()=>{"+js+"}")
        pg.wait_for_timeout(300)
        r=pg.evaluate("()=>{const L=[...document.querySelectorAll('.wlrow')].slice(0,4);const a=L[0].getBoundingClientRect(),z=L[L.length-1].getBoundingClientRect();return [a.left,a.top,a.width,z.bottom-a.top]}")
        pg.screenshot(path='/tmp/mx.png',clip={'x':r[0],'y':r[1],'width':r[2],'height':r[3]});shots.append((n,Image.open('/tmp/mx.png').copy()));ctx.close()
    b.close()
w,h=shots[0][1].size;pad=24;lh=44;cols=2;rows=(len(shots)+1)//2
im=Image.new('RGB',(cols*(w+pad)+pad,rows*(h+lh+pad)+pad+60),'#e9ebef');d=ImageDraw.Draw(im);d.text((pad,18),'Watchlist rows on phone: the "last" column',fill='#111',font=F)
for i,(n,x) in enumerate(shots):
    X=pad+(i%cols)*(w+pad);Y=60+pad+(i//cols)*(h+lh+pad);d.text((X,Y+8),n,fill='#111',font=F2);im.paste(x,(X,Y+lh))
im.save('tools/mock/dec23/watchlist-last-options.png');print('ok')
