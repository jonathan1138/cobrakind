exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw
D='tools/mock/dec24/trends/'
Z='#zz'*30
# 1 light gold back in the gold family; 2 one loud figure per side, spread and this week quieter, the tab's own count stronger;
# 3 dark rows: one lightness step, no outline; 4 the chip lens filled like the top tab (no outline); 5 dark cyan a touch softer
CSS=f"""
html[data-theme=light] body #app .hrow>.hsd.a>b:is({Z},b){{color:#8A5A00!important}}
html:not([data-theme=light]) body #app .hrow>.hsd.b>b:is({Z},b){{color:#5CD6E8!important}}
html body #app .hrow>:is(.hsp,.hwk)>b:is({Z},b){{font-weight:500!important;color:light-dark(#4A5263,#AEB6C8)!important}}
html body #app .hrow>.hsd.a>small:is({Z},small){{font-weight:600!important;color:var(--bone)!important}}
html:not([data-theme=light]) body #app .mppanel a.hrow:is({Z},a){{box-shadow:none!important;border-color:transparent!important;outline:0!important}}
html body #app .mpvw .mplens:is({Z},i){{box-shadow:none!important;border-color:transparent!important}}
"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    shots=[]
    for L in (False,True):
        for v in ('now','new'):
            ctx,pg,errs=page(b,False,L,SEED+';'+IMG+W);pg.set_viewport_size({'width':1300,'height':900});pg.goto(BASE+'#games');pg.wait_for_timeout(3500)
            if v=='new':pg.add_style_tag(content=CSS);pg.wait_for_timeout(300)
            r=pg.evaluate("(()=>{const p=document.querySelector('.hotb.mpb');p.scrollIntoView();const r=p.getBoundingClientRect();return [r.x,r.y,r.width]})()");pg.wait_for_timeout(500)
            r=pg.evaluate("(()=>{const r=document.querySelector('.hotb.mpb').getBoundingClientRect();return [r.x,r.y,r.width]})()")
            p=D+f'{"l" if L else "d"}{v}.png';pg.screenshot(path=p,clip={'x':r[0],'y':max(r[1],0),'width':r[2],'height':640});shots.append((('Light' if L else 'Dark')+(' - now' if v=='now' else ' - proposed'),p))
            ctx.close()
    ims=[Image.open(p) for _,p in shots];w,h=ims[0].size
    for k,nm in ((0,'dark'),(1,'light')):
        o=Image.new('RGB',(w*2+30,h+40),'#888');d=ImageDraw.Draw(o)
        for j in range(2):
            nmj,_=shots[k*2+j];d.text((10+j*(w+10),12),nmj,fill='black');o.paste(ims[k*2+j],(10+j*(w+10),32))
        o.save(D+f'{nm}.png')
