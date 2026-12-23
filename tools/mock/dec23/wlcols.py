# (Dec 23) mock: phone watchlist as columns (one header row: Want / Ask / Last), full screen, light and dark
exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
import json
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
watch=[{'ref':r,'c':1,'e':0,'at':i} for i,r in enumerate(['g:snes:1674','g:nes:334','g:snes:1671','g:snes:431','g:n64:42','g:nes:46','g:gameboy:500','g:genesis:443'])]
Z='html body #app .wlrow>.wsx.wsx3:is(#a#a#a#a#a#a#a#a,span)'
COMMON=f"""{Z}>span>small{{display:none!important}}{Z}{{grid-template-columns:58px 58px 64px!important;column-gap:6px!important;align-items:center!important}}
html body .mkhd{{display:grid;grid-template-columns:1fr 58px 58px 64px;column-gap:6px;align-items:end;padding:7px 14px 6px 16px;font:600 11px Inter,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:var(--mist);border-bottom:1px solid var(--hair);background:light-dark(#fff,#151d30)}}
html body .mkhd span{{text-align:right}}html body .mkhd span:first-child{{text-align:left}}"""
V=[('1  Columns: last shows its change under it',COMMON+f"{Z}>.wsl>small{{display:block!important}}{Z}>.wsl>small{{font-size:0!important}}{Z}>.wsl>small i{{font-size:11px!important}}"),
   ('2  Columns: change as its own column',COMMON.replace('58px 58px 64px','52px 52px 52px 46px').replace('1fr 58px 58px 64px','1fr 52px 52px 52px 46px')+f"{Z}>.wsc{{text-align:right;font:700 12px Inter,sans-serif}}{Z}>.wsc.wup{{color:light-dark(#16803c,#4ADE80)}}{Z}>.wsc.wdn{{color:light-dark(#b4234a,#FB7185)}}{Z}>.wsc.wflat{{color:var(--mist)}}")]
JS1="""()=>{document.querySelectorAll('.wlg.open .wlgh').forEach(h=>{const d=document.createElement('div');d.className='mkhd';d.innerHTML='<span>Item</span><span>Want</span><span>Ask</span><span>Last</span>';h.after(d)})}"""
JS2="""()=>{document.querySelectorAll('.wlg.open .wlgh').forEach(h=>{const d=document.createElement('div');d.className='mkhd';d.innerHTML='<span>Item</span><span>Want</span><span>Ask</span><span>Last</span><span>Chg</span>';h.after(d)});
 document.querySelectorAll('.wsx3').forEach(x=>{const i=x.querySelector('.wsl small i');const c=document.createElement('span');c.className='wsc';if(i){c.className+=' '+i.className;c.textContent=i.textContent}else c.textContent='–';x.appendChild(c)})}"""
shots=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for (n,css),js in zip(V,[JS1,JS2]):
        for th in ('light','dark'):
            ctx=b.new_context(viewport={'width':420,'height':912},is_mobile=True,has_touch=True,device_scale_factor=2);ctx.route('**/*',serve)
            ctx.add_init_script("try{localStorage.setItem('ck.theme','%s');localStorage.setItem('ck-onb','skip')}catch(e){}"%th+SEED+';'+IMG+W+";try{localStorage.setItem('ck-watch',%s)}catch(e){}"%json.dumps(json.dumps(watch)))
            pg=ctx.new_page();pg.goto(BASE+'#watchlist');pg.wait_for_timeout(3000)
            pg.add_style_tag(content=css);pg.evaluate(js);pg.wait_for_timeout(300)
            pg.screenshot(path='/tmp/mx.png');shots.append((n+(' (light)' if th=='light' else ' (dark)'),Image.open('/tmp/mx.png').resize((420,912)).copy()));ctx.close()
    b.close()
w,h=shots[0][1].size;pad=20;lh=46
im=Image.new('RGB',(4*(w+pad)+pad,h+lh+pad*2+10),'#e9ebef');d=ImageDraw.Draw(im)
for i,(n,x) in enumerate(shots):
    X=pad+i*(w+pad);d.text((X,pad),n.split('  ')[0]+' '+('light' if 'light' in n else 'dark'),fill='#111',font=F);im.paste(x,(X,pad+lh))
im.save('tools/mock/dec23/watchlist-columns.png');print([n for n,_ in shots])
