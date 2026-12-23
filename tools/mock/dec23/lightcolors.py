# (Dec 23) mock: light-mode Explore switch (Cards/Sets/All) colour options, and darker ruler blues. Renders the real page with overrides.
exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
SW=[('Now: coral',None),
 ('A  Marigold','#B87400','#EAA221','#2B1A00','234,162,33'),
 ('B  Deep marigold','#A35A00','#D98A00','#FFFFFF','217,138,0'),
 ('C  Cobra teal','#0F766E','#0F766E','#FFFFFF','15,118,110'),
 ('D  Violet','#6D28D9','#6D28D9','#FFFFFF','109,40,217'),
 ('E  Raspberry','#BE185D','#BE185D','#FFFFFF','190,24,93')]
RU=[('Now #185A86','#185A86',0),('R1 #134C73','#134C73',0),('R2 #0F3F63','#0F3F63',0),('R3 #0A4A8C (deeper, richer)','#0A4A8C',0),('F1 filled #0F3F63','#0F3F63',1),('F2 filled #0A4A8C','#0A4A8C',1)]
def hx(h):return ','.join(str(int(h[i:i+2],16)) for i in (1,3,5))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':420,'height':912},is_mobile=True,has_touch=True,device_scale_factor=2);ctx.route('**/*',serve)
    ctx.add_init_script("try{localStorage.setItem('ck.theme','light');localStorage.setItem('ck-onb','skip')}catch(e){}"+SEED+';'+IMG+W)
    pg=ctx.new_page();pg.goto(BASE+'#pokemon');pg.wait_for_timeout(3000)
    sw=[]
    for v in SW:
        pg.evaluate("()=>{const e=document.getElementById('mockx');if(e)e.remove()}")
        if v[1]:
            n,t,on,ont,rgb=v;S='html body .brgrp .xsw:is(#a#a#a#a#a#a#a#a#a#a,span)'
            pg.add_style_tag(content=f"{S}{{background:rgba({rgb},.12)!important;box-shadow:inset 0 0 0 1px rgba({rgb},.6)!important}}{S} button{{color:{t}!important}}{S} button.on{{background:{on}!important;color:{ont}!important}}")
            pg.evaluate("()=>{const s=document.querySelectorAll('style');s[s.length-1].id='mockx'}")
        pg.wait_for_timeout(150);r=pg.evaluate("()=>{const q=document.querySelector('.brgrp').getBoundingClientRect();return [q.left,q.top,q.width,q.height]}")
        pg.screenshot(path='/tmp/mx.png',clip={'x':r[0]-6,'y':r[1]-6,'width':r[2]+12,'height':r[3]+12});sw.append((v[0],Image.open('/tmp/mx.png').copy()))
    pg.evaluate("()=>{const e=document.getElementById('mockx');if(e)e.remove()}")
    orig=pg.evaluate("()=>[...document.querySelectorAll('style')].map(s=>s.textContent)")
    ru=[]
    for n,c,fill in RU:
        pg.evaluate("()=>{const e=document.getElementById('mockr');if(e)e.remove()}")
        if fill:
            S=':is(#a#a#a#a#a#a#a#a#a#a#a#a#a#a,b)';pg.add_style_tag(content=f"html body .mptabs>.pill.on:not(#x){S.replace('b)','button)')}{{background:{c}!important;color:#fff!important;border-color:{c}!important}}html body .mptabs>.pill.on:not(#x){S.replace('b)','button)')} *{{color:#fff!important;stroke:#fff!important}}html body .mpvt .pill.cen:not(#x){S.replace('b)','button)')}{{background:{c}!important;color:#fff!important;border-color:{c}!important;box-shadow:none!important;border-radius:999px!important}}");pg.evaluate("()=>{const s=document.querySelectorAll('style');s[s.length-1].id='mockr'}")
        pg.evaluate("([o,c,r])=>{[...document.querySelectorAll('style')].forEach((s,i)=>{if(o[i]&&(o[i].includes('#185A86')||o[i].includes('24,90,134')))s.textContent=o[i].split('#185A86').join(c).split('24,90,134').join(r)})}",[orig,c,hx(c)])
        pg.wait_for_timeout(200);r=pg.evaluate("()=>{const a=document.querySelector('.mptabs').getBoundingClientRect(),b=document.querySelector('.mpvt').getBoundingClientRect();return [a.left,a.top,a.width,b.bottom-a.top]}")
        pg.screenshot(path='/tmp/mx.png',clip={'x':r[0]-4,'y':r[1]-4,'width':r[2]+8,'height':r[3]+8});ru.append((n,Image.open('/tmp/mx.png').copy()))
    b.close()
def sheet(L,cols,out,title):
    w,h=L[0][1].size;pad=24;lh=44
    rows=(len(L)+cols-1)//cols;im=Image.new('RGB',(cols*(w+pad)+pad,rows*(h+lh+pad)+pad+60),'#e9ebef');d=ImageDraw.Draw(im);d.text((pad,18),title,fill='#111',font=F)
    for i,(n,x) in enumerate(L):
        X=pad+(i%cols)*(w+pad);Y=60+pad+(i//cols)*(h+lh+pad);d.text((X,Y),n,fill='#111',font=F);im.paste(x,(X,Y+lh))
    im.save(out)
sheet(sw,2,'tools/mock/dec23/explore-switch-options.png','Light mode: Explore switch (Cards / Sets / All)')
sheet(ru,2,'tools/mock/dec23/ruler-blues.png','Light mode: slide ruler blue, darker')
print('ok')
