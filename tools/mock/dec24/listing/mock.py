# Mock only (nothing built): a listing page (Dana K.'s Lolo 2 for sale, opened from the #g-nes-46 board) on the colour list.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
import io
from PIL import Image,ImageDraw
D='tools/mock/dec24/listing/'
Z='#zz'*90
def S(sel,tag,body): return f"html body #app {sel}:is({Z},{tag}){{{body}}}\n"
T=open('tools/mock/dec24/market/market.css').read().split('html body:is(#zz,body)')[0]
C=T+"html:is(#zz,html),html body:is(#zz,body){background:var(--n-bg)!important}\n"
C+=S('.crumb .back','button','background:var(--n-s2)!important;background-image:none!important;border:0!important;box-shadow:none!important;color:var(--n-t1)!important')
C+=S('.pphead.pphero','div','background:var(--n-s1)!important;background-image:none!important;box-shadow:none!important;border:0!important')
C+=f"html body #app .pphead.pphero:is({Z},div)::before,html body #app .pphead.pphero:is({Z},div)::after{{display:none!important}}\n"
C+=S('.pphead .pprib.b','span','background:var(--x-sell)!important;background-image:none!important;box-shadow:none!important;color:light-dark(#fff,#0E1524)!important')
C+=S('.pphead .pprib.a','span','background:var(--x-want)!important;background-image:none!important;box-shadow:none!important;color:light-dark(#fff,#0E1524)!important')
C+=S('.pphead :is(h1,.ppprice b,.pphw b)','h1','color:var(--n-t1)!important')
C+=S('.pphead :is(.ppprice span,.pphw small)','span','color:var(--n-t2)!important')
C+=S('.pphead .av','span','box-shadow:none!important')
C+=S('.ppacts .pa.ghost','button','background:transparent!important;border:1px solid var(--n-line)!important;color:var(--n-t1)!important;box-shadow:none!important')
C+=S('.ppacts .pa.tr','button','background:var(--n-s2)!important;background-image:none!important;border:0!important;color:var(--n-t1)!important;box-shadow:none!important')
C+=S('.ppacts .pa.tr *','svg','color:var(--n-t1)!important')
C+=S('.ppacts .pa.a','button','background:var(--x-want)!important;background-image:none!important;border:0!important;color:light-dark(#fff,#0E1524)!important;box-shadow:none!important')
C+=S('.ppmini button','button','background:transparent!important;border:1px solid var(--n-line)!important;color:var(--n-t2)!important;box-shadow:none!important')
C+=S('dl.ppfacts','dl','background:var(--n-s1)!important;background-image:none!important;box-shadow:none!important;border:0!important')
C+=S('dl.ppfacts>div','div','border-color:var(--n-line)!important;background:transparent!important')
C+=S('dl.ppfacts dt','dt','color:var(--n-t2)!important')
C+=S('dl.ppfacts dd','dd','color:var(--n-t1)!important')
C+=S('.lpsx','div','background:var(--n-s1)!important;background-image:none!important;box-shadow:none!important;border:0!important')
C+=S('.lpsx .hmsp','span','background:var(--n-s2)!important;box-shadow:none!important;border:0!important;color:var(--n-t2)!important')
C+=S('.lpsx .hmsp b','b','color:var(--n-t1)!important')
C+=S('.lpsx small','small','color:var(--n-t2)!important')
C+=S('.ppcarw .ppcar','div','background:var(--n-s1)!important;background-image:none!important;box-shadow:none!important;border:0!important')
C+=S('.ppcar .ppnav','button','background:var(--n-s2)!important;border:0!important;color:var(--n-t1)!important;box-shadow:none!important;backdrop-filter:none!important')
C+=S('.ppcar :is(.ppcount,.ppzi)','span','background:var(--n-s2)!important;color:var(--n-t1)!important;box-shadow:none!important;backdrop-filter:none!important;border:0!important')
C+=S('.ppcar .ppdots button','button','background:var(--n-s3)!important;box-shadow:none!important')
C+=S('.ppcar .ppdots button.on','button','background:var(--n-t1)!important')
C+=S('.ppc','section','background:var(--n-s1)!important;background-image:none!important;box-shadow:none!important;border:0!important')
C+=S('.ppc','a','background:var(--n-s1)!important;background-image:none!important;box-shadow:none!important;border:0!important')
C+=f"html body #app .ppc:is({Z},a,section)::before,html body #app .ppc:is({Z},a,section)::after{{display:none!important}}\n"
C+=S('.ppc :is(h3,.small,small)','h3','color:var(--n-t2)!important')
C+=S('.ppc .av','span','box-shadow:none!important')
C+=S('.ppdock .btn.a','button','background:var(--x-want)!important;background-image:none!important;border:0!important;color:light-dark(#fff,#0E1524)!important;box-shadow:none!important')
C+=S('.ppdock .btn.b','button','background:var(--x-sell)!important;background-image:none!important;border:0!important;color:light-dark(#fff,#0E1524)!important;box-shadow:none!important')
C+=S('.ppdock .btn *','span','color:inherit!important;opacity:.85')
C+=S('.ppdock','div','background:var(--n-s1)!important;background-image:none!important;box-shadow:none!important;border-top:1px solid var(--n-line)!important;backdrop-filter:none!important')
C+=f"@media (max-width:760px){{html body #app .lpsx .hmsp:is({Z},span){{display:none!important}}html body #app .lpsx:is({Z},div){{grid-template-columns:1fr 1fr!important}}html body #app .lpsx .lpb:is({Z},span){{justify-self:end!important;text-align:right!important}}}}\n"
C+=S('.ppcar .cvbox','div','background-image:none!important;background-color:var(--n-s1)!important')
C+=S('.ppR','div','background:transparent!important;background-image:none!important')
C+=f"html body #app :is(.ppR,.ppcarw,.ppcar):is({Z},div)::before,html body #app :is(.ppR,.ppcarw,.ppcar):is({Z},div)::after{{display:none!important}}\n"
C+=f"html[data-theme=light] body #app :is(.pprib,.ppdock,.ppdock *,.ppcar .ppnav,.ppcar .ppcount,.ppcar .ppzi,.ppacts .pa,.ppmini button):is({Z},div,button,span){{color-scheme:light!important}}\n"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for L in (False,True):
        for nm,ph in (('desktop',False),('phone',True)):
            ims=[]
            for v in ('now','new'):
                ctx,pg,errs=page(b,ph,L,SEED+';'+IMG+W)
                if not ph:pg.set_viewport_size({'width':1300,'height':900})
                pg.goto(BASE+'#g-nes-46');pg.wait_for_timeout(3000);pg.click('.hmc.b.dpc');pg.wait_for_timeout(2500)
                if v=='new':pg.add_style_tag(content=C);pg.wait_for_timeout(300)
                if ph:
                    a=Image.open(io.BytesIO(pg.screenshot()))
                    pg.evaluate("window.scrollTo(0,document.querySelector('dl.ppfacts').getBoundingClientRect().top+scrollY-110)");pg.wait_for_timeout(700)
                    bb=Image.open(io.BytesIO(pg.screenshot()))
                    im=Image.new('RGB',(a.width,a.height*2+20),'#777');im.paste(a,(0,0));im.paste(bb,(0,a.height+20))
                else:
                    im=Image.open(io.BytesIO(pg.screenshot(full_page=True)));im=im.crop((0,0,im.width,min(im.height,1050)))
                ims.append(im);ctx.close()
            w=ims[0].size[0];h=min(ims[0].size[1],ims[1].size[1]);sc=.5 if not ph else .42
            PW,PH=int(w*sc),int(h*sc);o=Image.new('RGB',(PW*2+30,PH+40),'#777');d=ImageDraw.Draw(o)
            for j,im in enumerate(ims):
                d.text((10+j*(PW+10),12),('NOW' if j==0 else 'PROPOSED')+(' - light' if L else ' - dark'),fill='white');o.paste(im.crop((0,0,w,h)).resize((PW,PH)),(10+j*(PW+10),32))
            o.save(D+f"{'light' if L else 'dark'}_{nm}.png")
open(D+'listing.css','w').write(C)
