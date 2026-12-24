# Mock only (nothing built): a market page (#games) on the navy scale; flat sheet, rows as a true list, one loud figure per side.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
import io,sys
from PIL import Image,ImageDraw
D='tools/mock/dec24/market/'
Z='#zz'*80
def S(sel,tag,body): return f"html body #app {sel}:is({Z},{tag}){{{body}}}\n"
T=""":root{--n-bg:light-dark(#F4F6F9,#0E1524);--n-s1:light-dark(#FFFFFF,#151D2E);--n-s2:light-dark(#EDF0F5,#1C2538);--n-s3:light-dark(#E3E8EF,#2A354B);--n-line:light-dark(#DDE2EA,#2A354B);
--n-t1:light-dark(#0E1524,#E7E9EE);--n-t2:light-dark(#4E576B,#9199AC);--n-t3:light-dark(#6B7487,#65718B);
--x-want:light-dark(#8A5A00,#F5B82E);--x-sell:light-dark(#0D6E89,#67E8F9);--x-up:light-dark(#00873C,#4ADE80);--x-dn:light-dark(#C2364D,#FB7185)}
html body:is(#zz,body){background:var(--n-bg)!important}
"""
C=T
# crumb back button: neutral
C+=S('.crumb .back','button','background:var(--n-s2)!important;background-image:none!important;border:0!important;box-shadow:none!important;color:var(--n-t1)!important')
# Explore bar: one flat surface, tiles one step up, no outlines or shadows
C+=S('.brgrp','div','background:var(--n-s1)!important;background-image:none!important;border:0!important;box-shadow:none!important')
C+=S('.brgrp a','a','background:var(--n-s2)!important;background-image:none!important;border:0!important;box-shadow:none!important')
C+=S('.brgrp a b','b','color:var(--n-t1)!important')
C+=S('.brgrp a :is(small,span)','small','color:var(--n-t2)!important')
C+=S('.brgrp a span','span','color:var(--n-t2)!important')
C+=S('a.brbrowse','a','background:var(--n-s1)!important;background-image:none!important;border:0!important;box-shadow:none!important;color:var(--n-t1)!important')
C+=S('.brgrp .xsw','span','background:var(--n-s2)!important;box-shadow:none!important')
C+=S('.mjoin','button','background:transparent!important;border:1px solid var(--n-line)!important;color:var(--n-t1)!important;box-shadow:none!important')
C+=S('.hero h1','h1','color:var(--n-t1)!important')
C+=S('.hero :is(.lede,p)','p','color:var(--n-t2)!important')
# the market sheet: flat, no gold-to-cyan line on top
C+=S('.hotb.mpb','div','background:var(--n-s1)!important;background-image:none!important;border:1px solid var(--n-line)!important;box-shadow:none!important')
C+=f"html body #app .hotb.mpb:is({Z},div)::before{{display:none!important}}\n"
C+=S('.hotb.mpb .mpvw','div','background:transparent!important;box-shadow:none!important')
C+=S('.hotb.mpb .mptabs','div','box-shadow:inset 0 -1px 0 var(--n-line)!important')
C+=S('.hotb.mpb .mptabs .pill','button','color:var(--n-t2)!important')
C+=S('.hotb.mpb .mptabs .pill.on','button','background:var(--n-s2)!important;color:var(--n-t1)!important;box-shadow:none!important')
C+=S('.hotb.mpb .mplens','i','background:light-dark(rgba(14,21,36,.09),rgba(255,255,255,.10))!important;box-shadow:none!important;border:0!important')
C+=S('.hotb.mpb .mpvt .pill','button','color:var(--n-t2)!important')
C+=S('.hotb.mpb .mpvt .pill.on','button','color:var(--n-t1)!important')
C+=S('.hotb.mpb .mpvt','div','background:var(--n-s2)!important;box-shadow:none!important;border:0!important')
# rows: a true list, hairline dividers, hover tint; no row cards
C+=S('.hotb.mpb a.hrow','a','background:transparent!important;background-image:none!important;box-shadow:none!important;border:0!important;border-radius:0!important;border-bottom:1px solid var(--n-line)!important;margin:0!important')
C+=S('.hotb.mpb a.hrow:hover','a','background:var(--n-s2)!important')
C+=S('.hotb.mpb .hrow .hrk','span','color:var(--n-t3)!important')
C+=S('.hotb.mpb .hrow .hti>b','b','color:var(--n-t1)!important')
C+=S('.hotb.mpb .hrow .hti>small','small','color:var(--n-t2)!important')
C+=S('.hotb.mpb .hrow>:is(.hsd,.hsp,.hwk)>small','small','color:var(--n-t2)!important')
C+=S('.hotb.mpb .hrow>.hsd.a>small','small','color:var(--n-t1)!important;font-weight:600!important')
C+=S('.hotb.mpb .hrow>.hsd.a>b','b','color:var(--x-want)!important')
C+=S('.hotb.mpb .hrow>.hsd.b>b','b','color:var(--x-sell)!important')
C+=S('.hotb.mpb .hrow>:is(.hsp,.hwk)>b','b','font-weight:500!important;color:var(--n-t2)!important')
C+=S('.hotb.mpb .hrow .hsd.hfirst','span','border:1px dashed var(--n-line)!important;background:transparent!important')
C+=S('.hotb.mpb .hrow .hsd.hfirst *','small','color:var(--n-t2)!important')
C+=S('.hotb.mpb .hrow .hsd.hfirst b','b','color:var(--n-t1)!important')
C+=S('.hotb.mpb .more','button','background:transparent!important;border:1px solid var(--n-line)!important;color:var(--n-t1)!important;box-shadow:none!important')
C+=S('.hotb.mpb .mpsub,.hotb.mpb .small','p','color:var(--n-t2)!important')
C+=f"html[data-theme=light] body #app .hotb.mpb :is(.mptabs,.mpvw,.mpvt,.pill,.mplens,.brgrp,.xsw):is({Z},div,button,i,span){{color-scheme:light!important}}\nhtml[data-theme=light] body #app :is(.brgrp,.brgrp *,.crumb .back):is({Z},div,a,span,b,small,button){{color-scheme:light!important}}\n"
SH=[('desktop',False),('phone',True)]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for L in (False,True):
        for nm,ph in SH:
            ims=[]
            for v in ('now','new'):
                ctx,pg,errs=page(b,ph,L,SEED+';'+IMG+W)
                if not ph:pg.set_viewport_size({'width':1300,'height':900})
                pg.goto(BASE+'#games');pg.wait_for_timeout(3500)
                if v=='new':pg.add_style_tag(content=C);pg.wait_for_timeout(300)
                im=Image.open(io.BytesIO(pg.screenshot(full_page=True)));ims.append(im.crop((0,0,im.width,min(im.height,1700 if not ph else 2300))));ctx.close()
            w,h=ims[0].size;h=min(h,ims[1].size[1]);sc=.5
            PW,PH=int(w*sc),int(h*sc);o=Image.new('RGB',(PW*2+30,PH+40),'#777');d=ImageDraw.Draw(o)
            for j,im in enumerate(ims):
                d.text((10+j*(PW+10),12),('NOW' if j==0 else 'PROPOSED')+(' - light' if L else ' - dark'),fill='white');o.paste(im.crop((0,0,w,h)).resize((PW,PH)),(10+j*(PW+10),32))
            o.save(D+f"{'light' if L else 'dark'}_{nm}.png")
open(D+'market.css','w').write(C)
