# Mock only (nothing built): an item page (#g-nes-46) with its board on the colour list (docs/COLOURS.md).
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
import io
from PIL import Image,ImageDraw
D='tools/mock/dec24/item/'
Z='#zz'*90
def S(sel,tag,body): return f"html body #app {sel}:is({Z},{tag}){{{body}}}\n"
T=open('tools/mock/dec24/market/market.css').read().split('html body:is(#zz,body)')[0]
C=T+"html body:is(#zz,body){background:var(--n-bg)!important}\n"
C+=S('.crumb .back','button','background:var(--n-s2)!important;background-image:none!important;border:0!important;box-shadow:none!important;color:var(--n-t1)!important')
# header card
C+=S('.ghead','div','background:var(--n-s1)!important;background-image:none!important;border:0!important;box-shadow:none!important')
C+=S('.ghead :is(h1,.gi>b)','h1','color:var(--n-t1)!important')
C+=S('.ghead :is(.addcoll,.addwl,.addsh)','button','background:transparent!important;border:1px solid var(--n-line)!important;color:var(--n-t1)!important;box-shadow:none!important')
C+=S('.ghead .addph','button','background:transparent!important;border:1px dashed var(--n-line)!important;color:var(--n-t2)!important;box-shadow:none!important')
C+=S('.ghead .addph *','svg','color:var(--n-t2)!important')
C+=S('.ghead .gpb','button','box-shadow:none!important')
C+=S('.ghead .figs','div','border-color:var(--n-line)!important;background:transparent!important;background-image:none!important;box-shadow:none!important')
C+=S('.ghead .figs>div','div','box-shadow:none!important;border-color:var(--n-line)!important')
C+=S('.ghead .ctlrow','div','border-color:var(--n-line)!important')
C+=S('.ghead .modesw','div','background:var(--n-s2)!important;box-shadow:none!important;border:0!important')
C+=S('.ghead .modesw .msm.on','button','background:var(--n-s3)!important;box-shadow:none!important')
C+=S('.ghead .ctlrow .pill','button','border:1px solid var(--n-line)!important;background:transparent!important;color:var(--n-t2)!important;box-shadow:none!important')
C+=S('.ghead .ctlrow .pill.on','button','background:var(--n-s2)!important;border-color:transparent!important;color:var(--n-t1)!important')
# the board: one flat surface; tints stay (they are the two sides) but softer; no glows, no gold-to-cyan line
C+=f"html body #app .book.gbk:is({Z},div)::before{{display:none!important}}\n"
C+=S('.hmbook.dpb','div','background:var(--n-s1)!important;background-image:none!important;border:1px solid var(--n-line)!important;box-shadow:none!important')
C+=f"html body #app .hmbook.dpb:is({Z},div)::before{{display:none!important}}\n"
C+=S('.hmbook.dpb .hmob.dpob','div','background:transparent!important;background-image:none!important;border-color:var(--n-line)!important')
C+=S('.hmbook.dpb .hmc.dpc','div','background:transparent!important;box-shadow:none!important')
C+=S('.hmbook.dpb .hmob .hmr','div','border-bottom:1px solid var(--n-line)!important;padding-bottom:4px!important')
C+=S('.hmbook.dpb .mapcta :is(b,em,span,i)','b','background:var(--n-s3)!important;color:var(--n-t1)!important')
C+=S('.hmbook.dpb .hmc.e','div','background:transparent!important;box-shadow:none!important;border:0!important')
C+=f"html body #app .hmbook.dpb .hmc:is({Z},div)::before{{opacity:.55!important}}\n"
C+=S('.hmbook.dpb .hmr.top .hmc.a','div','box-shadow:inset 0 0 0 1px light-dark(rgba(138,90,0,.40),rgba(245,184,46,.38))!important')
C+=S('.hmbook.dpb .hmr.top .hmc.b','div','box-shadow:inset 0 0 0 1px light-dark(rgba(13,110,137,.40),rgba(103,232,249,.38))!important')
C+=S('.hmbook.dpb .hmc>b','b','color:var(--n-t1)!important')
C+=S('.hmbook.dpb .hmc .hmwho span','span','color:var(--n-t2)!important')
C+=S('.hmbook.dpb .hmc .hmwho b','b','color:var(--n-t1)!important')
C+=f"@media (max-width:760px){{html body #app .hmbook.dpb .hmsp:is({Z},span){{display:none!important}}}}\n"
C+=S('.hmbook.dpb .hmsp','span','background:var(--n-s2)!important;box-shadow:none!important;border:0!important')
C+=S('.hmbook.dpb .mapcta','button','background:var(--n-s2)!important;background-image:none!important;border:0!important;box-shadow:none!important;color:var(--n-t1)!important')
C+=S('.hmbook.dpb .hmft','div','border-color:var(--n-line)!important')
C+=S('.hmbook.dpb .hmft small','small','color:var(--n-t2)!important')
C+=S('.hmbook.dpb .hmft b','b','color:var(--n-t1)!important')
C+=S(':is(.sec.rdeals,details.sec)','details','background:var(--n-s1)!important;background-image:none!important;box-shadow:none!important;border:0!important')
C+=S('.cowc','a','background:var(--n-s2)!important;border:0!important;box-shadow:none!important')
C+=f"html[data-theme=light] body #app :is(.ghead .modesw,.ghead .modesw *,.ghead .ctlrow .pill,.hmbook .mapcta,.hmbook .mapcta *,.hmbook .hmsp,.hmbook .hmsp *):is({Z},div,button,span,b,small){{color-scheme:light!important}}\n"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for L in (False,True):
        for nm,ph in (('desktop',False),('phone',True)):
            ims=[]
            for v in ('now','new'):
                ctx,pg,errs=page(b,ph,L,SEED+';'+IMG+W)
                if not ph:pg.set_viewport_size({'width':1300,'height':900})
                pg.goto(BASE+'#g-nes-46');pg.wait_for_timeout(3500)
                if v=='new':pg.add_style_tag(content=C);pg.wait_for_timeout(300)
                if ph:
                    # phone: the board sits in the pull-up sheet; show the header, then the board docked
                    a=Image.open(io.BytesIO(pg.screenshot()))
                    pg.evaluate("window.scrollTo(0,document.querySelector('.hmbook.dpb').getBoundingClientRect().top+scrollY-120)");pg.wait_for_timeout(900)
                    bb=Image.open(io.BytesIO(pg.screenshot()))
                    im=Image.new('RGB',(a.width,a.height*2+20),'#777');im.paste(a,(0,0));im.paste(bb,(0,a.height+20))
                else:
                    im=Image.open(io.BytesIO(pg.screenshot(full_page=True)));im=im.crop((0,0,im.width,min(im.height,1700)))
                ims.append(im);ctx.close()
            w,h=ims[0].size;h=min(h,ims[1].size[1]);sc=.5 if not ph else .42
            PW,PH=int(w*sc),int(h*sc);o=Image.new('RGB',(PW*2+30,PH+40),'#777');d=ImageDraw.Draw(o)
            for j,im in enumerate(ims):
                d.text((10+j*(PW+10),12),('NOW' if j==0 else 'PROPOSED')+(' - light' if L else ' - dark'),fill='white');o.paste(im.crop((0,0,w,h)).resize((PW,PH)),(10+j*(PW+10),32))
            o.save(D+f"{'light' if L else 'dark'}_{nm}.png")
open(D+'item.css','w').write(C)
