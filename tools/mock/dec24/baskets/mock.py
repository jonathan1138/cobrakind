# Mock only (nothing built): Baskets / All my stuff (#baskets) on the colour list, same treatment as the approved home card.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
import io
from PIL import Image,ImageDraw
D='tools/mock/dec24/baskets/'
Z='#zz'*90
def S(sel,tag,body): return f"html body #app {sel}:is({Z},{tag}){{{body}}}\n"
FLAT='background-image:none!important;box-shadow:none!important;border:0!important'
T=open('tools/mock/dec24/market/market.css').read().split('html body:is(#zz,body)')[0]
C=T+"html:is(#zz,html),html body:is(#zz,body){background:var(--n-bg)!important}\n"
# header
C+=S('.bkhero h1','h1','color:var(--n-t1)!important')
C+=S('.bkhero .lede','p','color:var(--n-t2)!important')
C+=S('.bkhero .hchips button','button','background:var(--n-s2)!important;'+FLAT+';color:var(--n-t2)!important')
C+=S('.bkhero .hchips button b','b','color:var(--n-t1)!important')
C+=S(':is(.bkmh2 h2,.bkexh h2)','h2','color:var(--n-t1)!important')
C+=S(':is(.bkmh2 h2 small,.bkexh small,.bmlab,.bmlab i,.bkwh)','small','color:var(--n-t2)!important')
C+=S('.bkhubh .bknew2','button','background:transparent!important;border:1px solid var(--n-line)!important;color:var(--n-t1)!important;box-shadow:none!important')
C+=S('.bkhubh .bknew2 *','svg','color:var(--n-t1)!important')
# My Stuff hub: outer card s1, the All my stuff card one step up (s2), like the home sample
C+=S('.bkhubg','div','background:var(--n-s1)!important;'+FLAT)
C+=S('.bkhubg .pfpt','div','border-color:var(--n-line)!important;background:transparent!important')
C+=S('.bkhubg .pfpt :is(b,strong,b *)','b','color:var(--n-t1)!important')
C+=S('.bkhubg .pfpt :is(small,span:not([class*=up]):not([class*=dn]))','small','color:var(--n-t2)!important')
C+=S('.bkhc','div','background:var(--n-s2)!important;'+FLAT)
C+=f"html body #app .bkhc:is({Z},div)::before,html body #app .bkhc:is({Z},div)::after{{display:none!important}}\n"
C+=S('.bkhc :is(b,h3,.bkhct b)','b','color:var(--n-t1)!important')
C+=S('.bkhc a','a','color:var(--n-t2)!important')
C+=S('.bkhc .bka2o','button','background:transparent!important;border:1px solid var(--n-line)!important;color:var(--n-t1)!important;box-shadow:none!important')
C+=S('.bkhc .bka2o *','svg','color:var(--n-t1)!important')
C+=S('.bkhvb','button','background:var(--n-s2)!important;'+FLAT)
C+=S('.bkhvb b','b','color:var(--n-t1)!important')
C+=S('.bkhvb small','small','color:var(--n-t2)!important')
# Manage my baskets and listings
C+=S(':is(.bkll,.bkex)','section','border-color:var(--n-line)!important')
C+=S('.bmnew .bknew2','button','background:transparent!important;border:1px solid var(--n-line)!important;color:var(--n-t1)!important;box-shadow:none!important')
C+=S('.bmnew .bknew2.bms *','svg','color:var(--x-sell)!important')
C+=S('.bmnew .bknew2.bmw *','svg','color:var(--x-want)!important')
C+=S('.bmcards>.bmc','button','background:var(--n-s1)!important;'+FLAT+';border:1px solid transparent!important')
C+=S('.bmcards>.bmc.on','button','background:var(--n-s2)!important;border-color:var(--n-t3)!important')
C+=S('.bmcards>.bmc small','small','color:var(--n-t2)!important')
C+=S('.bmcards>.bmc i','i','color:var(--n-t2)!important')
C+=S('.bmcards>.bmc b','b','color:var(--n-t1)!important')
C+=S('.bmcards>.bmc :is(b.k,b.s)','b','color:var(--n-t1)!important')
C+=f"html body #app .bmcards>.bmc:is({Z},button)::before,html body #app .bmcards>.bmc:is({Z},button)::after{{display:none!important}}\n"
C+=S('.bmcards>.bmc small::before','small','')
C+=f"html body #app .bmcards>.bmc[data-bmv*=sale] small:is({Z},small)::before,html body #app .bmcards>.bmc[data-bmv=lsale] small:is({Z},small)::before,html body #app .bmcards>.bmc[data-bmv*=sell] small:is({Z},small)::before{{content:'';display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--x-sell);margin-right:6px;vertical-align:1px}}\n"
C+=f"html body #app .bmcards>.bmc[data-bmv*=want] small:is({Z},small)::before{{content:'';display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--x-want);margin-right:6px;vertical-align:1px}}\n"
C+=S('.bmcards :is(.bmdone,button:not(.bmc))','button','background:transparent!important;border:1px solid var(--n-line)!important;box-shadow:none!important;color:var(--n-t2)!important')
C+=S('.bmbox','div','background:var(--n-s1)!important;'+FLAT)
C+=S('.bmbox h3','h3','color:var(--n-t1)!important')
C+=S('.bmbox .bmq','label','background:var(--n-s2)!important;border:0!important;box-shadow:none!important')
C+=S('.bmbox .bmf','button','background:transparent!important;border:1px solid var(--n-line)!important;color:var(--n-t2)!important;box-shadow:none!important')
C+=S('.bmbox .bmf.on','button','background:var(--n-s2)!important;border-color:transparent!important;color:var(--n-t1)!important')
C+=S('.bmbox .bmhead','div','border-color:var(--n-line)!important')
C+=S('.bmbox .bmhs','button','color:var(--n-t3)!important')
C+=S('.bmbox .bmr','a','background:transparent!important;'+FLAT+';border-bottom:1px solid var(--n-line)!important;border-radius:0!important')
C+=S('.bmbox .bmr b','b','color:var(--n-t1)!important')
C+=S('.bmbox .bmr :is(small,i)','small','color:var(--n-t2)!important')
# phone sheet
C+=S('.pfh.pug','section','background:var(--n-s1)!important;'+FLAT+';border-top:1px solid var(--n-line)!important')
C+=f"html body #app .pfh.pug:is({Z},section)::before,html body #app .pfh.pug:is({Z},section)::after{{display:none!important}}\n"
C+=S('.pfscroll .bkmh2','div','background:transparent!important;'+FLAT+';border-bottom:1px solid var(--n-line)!important;border-radius:0!important')
C+=S('.pfscroll .bkmh2 h2 span','span','color:var(--n-t2)!important')
C+=S('.pfscroll .bkcol','section','background:transparent!important;'+FLAT)
C+=S('.pfscroll .bknew2','button','background:transparent!important;border:1px solid var(--n-line)!important;color:var(--n-t1)!important;box-shadow:none!important')
C+=S('.pfscroll .bknew2 *','svg','color:var(--n-t1)!important')
C+=S('.bkpunw .bkpun','button','background:transparent!important;border:1px solid var(--n-line)!important;color:var(--n-t1)!important;box-shadow:none!important')
C+=S('.bkpunw .bkpun.s *','svg','color:var(--x-sell)!important')
C+=S('.bkpunw .bkpun.w *','svg','color:var(--x-want)!important')
C+=S('.bkall2','section','background:var(--n-s2)!important;'+FLAT)
C+=f"html body #app .bkall2:is({Z},section)::before,html body #app .bkall2:is({Z},section)::after{{display:none!important}}\n"
C+=S('.bkall2 :is(b,.bka2n)','b','color:var(--n-t1)!important')
C+=S('.bkall2 .bkmrt small','small','color:var(--n-t2)!important')
C+=S('.bkall2 .bka2o','button','background:transparent!important;border:1px solid var(--n-line)!important;color:var(--n-t1)!important;box-shadow:none!important')
C+=S('.bkall2 .bka2o *','svg','color:var(--n-t1)!important')
C+=S('.pfscroll .bkcb','div','background:transparent!important;'+FLAT+';border-radius:0!important')
C+=S('.pfscroll .bklab','p','color:var(--n-t2)!important;border-color:var(--n-line)!important')
C+=S('.pfscroll :is(.bkr2,.bkli)','div','background:transparent!important;box-shadow:none!important;border:0!important;border-bottom:1px solid var(--n-line)!important;border-radius:0!important')
C+=S('.pfscroll :is(.bkr2,.bkli)','a','background:transparent!important;box-shadow:none!important;border:0!important;border-bottom:1px solid var(--n-line)!important;border-radius:0!important')
C+=S('.pfscroll :is(.bkr2,.bkli) b','b','color:var(--n-t1)!important')
C+=S('.pfscroll :is(.bkr2,.bkli) :is(small,i)','small','color:var(--n-t2)!important')
C+=S('.pfscroll .bkliv','b','color:var(--n-t1)!important;font-size:14px!important;font-weight:600!important')
C+=S('.pfscroll .bklia','span','background:var(--n-s2)!important')
C+=f"html body #app .pfscroll .bkcol:is({Z},section)::after{{display:none!important}}\n"
C+=S('.pfscroll .bkrow3','div','gap:0!important;padding:0!important')
C+=S('.pfscroll .bkcol','section','border-radius:0!important;margin:0!important;border-top:6px solid var(--n-bg)!important')
C+=S('.pfscroll .bkcol.bkc1','section','border-top:0!important')
C+=f"html body button#ckshdn:is({Z},button){{background:var(--n-s2)!important;color:var(--n-t1)!important;box-shadow:0 0 0 1px var(--n-line)!important}}\n"
# Explore
C+=S('.bkexf .pill','button','background:transparent!important;border:1px solid var(--n-line)!important;color:var(--n-t2)!important;box-shadow:none!important')
C+=S('.bkexf .pill.on','button','background:var(--n-s2)!important;border-color:transparent!important;color:var(--n-t1)!important')
C+=S('.bkexm','section','border-color:var(--n-line)!important')
C+=S('.bkexar','button','background:var(--n-s2)!important;'+FLAT+';color:var(--n-t1)!important')
C+=S('.bkexc','a','background:var(--n-s1)!important;'+FLAT)
C+=f"html body #app .bkexc:is({Z},a)::before,html body #app .bkexc:is({Z},a)::after{{display:none!important}}\n"
C+=f"html[data-theme=light] body #app :is(.bkhero .hchips button,.bkhc,.bkhc *,.bkall2,.bkall2 *,.pfscroll .bkmh2,.pfscroll .bkmh2 *,.bkpun,.bkpun *,.bmcards>.bmc,.bmcards>.bmc *,.bmbox .bmf,.bkexf .pill,.bkexar):is({Z},div,button,span,b,small,i,a){{color-scheme:light!important}}\n"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for L in (False,True):
        for nm,ph in (('desktop',False),('phone',True)):
            ims=[]
            for v in ('now','new'):
                ctx,pg,errs=page(b,ph,L,SEED+';'+IMG+W)
                if not ph:pg.set_viewport_size({'width':1300,'height':900})
                pg.goto(BASE+'#baskets');pg.wait_for_timeout(3500)
                if v=='new':pg.add_style_tag(content=C);pg.wait_for_timeout(300)
                if ph:
                    sh=[]
                    for sel in (None,'.bkc2'):
                        if sel:pg.evaluate(f"window.scrollTo(0,document.querySelector('{sel}').getBoundingClientRect().top+scrollY-70)");pg.wait_for_timeout(700)
                        sh.append(Image.open(io.BytesIO(pg.screenshot())))
                    im=Image.new('RGB',(sh[0].width,sh[0].height*2+20),'#777');im.paste(sh[0],(0,0));im.paste(sh[1],(0,sh[0].height+20))
                else:
                    im=Image.open(io.BytesIO(pg.screenshot(full_page=True)));im=im.crop((0,0,im.width,min(im.height,1900)))
                ims.append(im);ctx.close()
            w=ims[0].size[0];h=min(ims[0].size[1],ims[1].size[1]);sc=.5 if not ph else .42
            PW,PH=int(w*sc),int(h*sc);o=Image.new('RGB',(PW*2+30,PH+40),'#777');d=ImageDraw.Draw(o)
            for j,im in enumerate(ims):
                d.text((10+j*(PW+10),12),('NOW' if j==0 else 'PROPOSED')+(' - light' if L else ' - dark'),fill='white');o.paste(im.crop((0,0,w,h)).resize((PW,PH)),(10+j*(PW+10),32))
            o.save(D+f"{'light' if L else 'dark'}_{nm}.png")
open(D+'baskets.css','w').write(C)
