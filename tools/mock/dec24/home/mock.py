# Mock only (nothing built): the home page on one navy scale (hue 221) + gold / cyan / green / red only, flat surfaces, no gradients.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
import io
from PIL import Image,ImageDraw
D='tools/mock/dec24/home/'
Z='#zz'*40
def S(sel,tag,body): return f"html body #app {sel}:is({Z},{tag}){{{body}}}\n"
T=""":root{--n-bg:light-dark(#F4F6F9,#0E1524);--n-s1:light-dark(#FFFFFF,#151D2E);--n-s2:light-dark(#EDF0F5,#1C2538);--n-line:light-dark(#DDE2EA,#2A354B);
--n-t1:light-dark(#0E1524,#E7E9EE);--n-t2:light-dark(#4E576B,#9199AC);--n-t3:light-dark(#6B7487,#65718B);
--x-want:light-dark(#8A5A00,#F5B82E);--x-sell:light-dark(#0D6E89,#67E8F9);--x-up:light-dark(#00873C,#4ADE80)}
html body:is(#zz,body){background:var(--n-bg)!important}
"""
CSS=T
CSS+=S('.w.hero.hmhub','div','background:transparent!important;background-image:none!important')
CSS+=S('.w.hero.hmhub h1','h1','color:var(--n-t1)!important')
CSS+=S('.w.hero.hmhub .lede','p','color:var(--n-t2)!important')
CSS+=S('.w.hero.hmhub .lede *','span','color:inherit!important')
# buttons: one filled primary, the rest quiet outlines; no gold / cyan outlines
CSS+=S('.hmbtn','a','background:transparent!important;background-image:none!important;border:1px solid var(--n-line)!important;color:var(--n-t1)!important;box-shadow:none!important')
CSS+=S('.hmbtn.pri','a','background:var(--n-t1)!important;border-color:var(--n-t1)!important;color:var(--n-bg)!important')
# sample market card: flat raised surface; the board keeps its two tints (meaning) but softer
CSS+=S('.hmbook','a','background:var(--n-s1)!important;background-image:none!important;border:1px solid var(--n-line)!important;box-shadow:none!important')
CSS+=S('.hmbook .hmbh b','b','color:var(--n-t1)!important')
CSS+=S('.hmbook .hmbh small','small','color:var(--n-t2)!important')
CSS+=S('.hmbook .hmtag','span','background:var(--n-s2)!important;color:var(--n-t2)!important;box-shadow:none!important;border:0!important')
CSS+=S('.hmbook .hmsp','span','background:var(--n-s2)!important;box-shadow:none!important;border:0!important;color:var(--n-t1)!important')
CSS+=S('.hmbook .hmsp *','b','color:var(--n-t1)!important')
CSS+=S('.hmbook .hmc.a','div','background:light-dark(rgba(138,90,0,.06),rgba(245,184,46,.07))!important;background-image:none!important;box-shadow:none!important;border:0!important')
CSS+=S('.hmbook .hmc.b','div','background:light-dark(rgba(13,110,137,.06),rgba(103,232,249,.06))!important;background-image:none!important;box-shadow:none!important;border:0!important')
CSS+=S('.hmbook .hmr.top .hmc.a','div','box-shadow:inset 0 0 0 1px light-dark(rgba(138,90,0,.35),rgba(245,184,46,.35))!important')
CSS+=S('.hmbook .hmr.top .hmc.b','div','box-shadow:inset 0 0 0 1px light-dark(rgba(13,110,137,.35),rgba(103,232,249,.35))!important')
CSS+=f"html body #app .hmbook .hmc:is({Z},div)::before{{opacity:.55!important}}\n"
CSS+=S('.hmbook .hmc.a>b','b','color:var(--x-want)!important')
CSS+=S('.hmbook .hmc.b>b','b','color:var(--x-sell)!important')
CSS+=S('.hmbook .hmwho span','span','color:var(--n-t2)!important')
CSS+=S('.hmbook .hmft','div','border-color:var(--n-line)!important')
CSS+=S('.hmbook .hmft b','b','color:var(--n-t1)!important')
CSS+=S('.hmbook .hmft small','small','color:var(--n-t2)!important')
CSS+=S('.hmbook .hmopen','span','color:var(--n-t1)!important')
# stats, eyebrows, headings
CSS+=S('.hmstats','section','border-color:var(--n-line)!important')
CSS+=S('.hmstats b','b','color:var(--n-t1)!important')
CSS+=S('.hmstats span','span','color:var(--n-t2)!important')
CSS+=S(':is(.hmkick,.hmcmt>.k)','p','color:var(--n-t2)!important')
CSS+=S('.hm h2','h2','color:var(--n-t1)!important')
CSS+=S(':is(.hmsh,.hmcmt)>p:not(.hmkick):not(.k)','p','color:var(--n-t2)!important')
# steps: no cards, no coloured numbers or arrows; a hairline above each step
CSS+=S('.hmsteps>li','li','background:transparent!important;background-image:none!important;box-shadow:none!important;border:0!important;border-top:1px solid var(--n-line)!important;border-radius:0!important')
CSS+=S('.hmsteps>li>.hmn','span','background:var(--n-s2)!important;color:var(--n-t1)!important;box-shadow:none!important;border:0!important')
CSS+=S('.hmsteps>li>b','b','color:var(--n-t1)!important')
CSS+=S('.hmsteps>li>span:not(.hmn)','span','color:var(--n-t2)!important')
CSS+=S('.hmsteps>.hmarr','i','color:var(--n-t3)!important')
CSS+=S('.hmsteps>.hmarr svg','svg','color:var(--n-t3)!important;stroke:var(--n-t3)!important')
CSS+=S('.hmsteps .hmarr svg *','path','stroke:var(--n-t3)!important;color:var(--n-t3)!important')
CSS+=S('.hmcmc>a','a','background:transparent!important;border:1px solid var(--n-line)!important;color:var(--n-t1)!important;box-shadow:none!important')
CSS+=S('.hmcmc>a.p','a','background:var(--n-t1)!important;border-color:var(--n-t1)!important;color:var(--n-bg)!important')
CSS+=S('.hmcmc>a.p *','svg','color:var(--n-bg)!important;stroke:var(--n-bg)!important')
# sample basket panel: one surface, a true list inside
CSS+=S('.hmcmp2','div','background:var(--n-s1)!important;background-image:none!important;border:1px solid var(--n-line)!important;box-shadow:none!important')
CSS+=S('.hmcmp2 .hd span','span','background:var(--n-s2)!important;border:0!important;color:var(--n-t2)!important')
CSS+=S('.hmcmp2 .all','div','background:var(--n-s2)!important;background-image:none!important;border:0!important;box-shadow:none!important')
CSS+=S('.hmcmp2 .all b','b','color:var(--n-t1)!important')
CSS+=S('.hmcmp2 .all small','small','color:var(--n-t2)!important')
CSS+=S('.hmcmp2 .all .bt i','i','border:1px solid var(--n-line)!important;color:var(--n-t1)!important;background:transparent!important')
CSS+=S('.hmcmp2 .r','div','background:transparent!important;background-image:none!important;border:0!important;border-top:1px solid var(--n-line)!important;border-radius:0!important;box-shadow:none!important')
CSS+=S('.hmcmp2 .r b','b','color:var(--n-t1)!important')
CSS+=S('.hmcmp2 .r b>i','i','color:var(--n-t2)!important')
CSS+=S('.hmcmp2 .r small','small','color:var(--n-t2)!important')
CSS+=S('.hmcmp2 .r .v','span','color:var(--n-t1)!important')
CSS+=S('.hmcmp2 .r .t','span','background:transparent!important;border:0!important;box-shadow:none!important;padding:0!important;color:var(--x-sell)!important')
CSS+=S('.hmcmp2 .r.a .t','span','color:var(--x-want)!important')
CSS+=S('.hmcmp2 :is(.k,.lbl,h4,p)','p','color:var(--n-t2)!important')
# feature grid: flat cards, plain icons
CSS+=S('.hmcard','a','background:var(--n-s1)!important;background-image:none!important;box-shadow:none!important;border:0!important')
CSS+=S('.hmcard .hmic','span','background:transparent!important;box-shadow:none!important;color:var(--n-t2)!important')
CSS+=S('.hmcard b','b','color:var(--n-t1)!important')
CSS+=S('.hmcard>span:not(.hmic)','span','color:var(--n-t2)!important')
CSS+=S('.hmtrust','section','border-color:var(--n-line)!important')
CSS+=S('.hmtrust b','b','color:var(--n-t1)!important')
CSS+=S('.hmtrust span','span','color:var(--n-t2)!important')
CSS+=S('.hmend h2','h2','color:var(--n-t1)!important')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for L in (False,True):
        for ph in (False,True):
            ims=[]
            for v in ('now','new'):
                ctx,pg,errs=page(b,ph,L,SEED+';'+IMG+W)
                if not ph:pg.set_viewport_size({'width':1300,'height':900})
                pg.goto(BASE+'#welcome');pg.wait_for_timeout(3500)
                if v=='new':pg.add_style_tag(content=CSS);pg.wait_for_timeout(300)
                ims.append(Image.open(io.BytesIO(pg.screenshot(full_page=True))));ctx.close()
            w,h=ims[0].size;h=min(h,ims[1].size[1]);sc=.5 if not ph else .5
            PW,PH=int(w*sc),int(h*sc);o=Image.new("RGB",(PW*2+30,PH+40),'#777');d=ImageDraw.Draw(o)
            for j,im in enumerate(ims):
                d.text((10+j*(PW+10),12),('NOW' if j==0 else 'PROPOSED')+(' - light' if L else ' - dark'),fill='white');o.paste(im.crop((0,0,w,h)).resize((PW,PH)),(10+j*(PW+10),32))
            o.save(D+f"{'light' if L else 'dark'}_{'phone' if ph else 'desktop'}.png")
open(D+'home.css','w').write(CSS)
