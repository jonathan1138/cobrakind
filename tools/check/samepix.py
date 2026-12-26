# Same look, before and after: pages drawn from an older index.html and from this one, phone and desktop, light and dark, pixel by pixel.
# samepix.py OLD.html [route or 'route>>script' ...]   (the script opens a dialog on that page)
#   (pictures answered with one test photo; random lines and times are frozen). Writes /tmp/sp/*.png for pages that differ
import sys,re,io,os
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
from PIL import Image,ImageChops
OLD=open(sys.argv[1]).read();R=sys.argv[2:] or ['home','games','modern','pinball','funko','arcade','phones','cars','pokemon','mtg','otcg','lego','coins','bullion','handheld','coins-all','pinball-all','franchises','search','g-snes-431','g-snes-431-reviews','pm-20','fk-1306','basket-mystuff','baskets','watchlist','messages','me-posts','me','makers','p-snes','jobs','m-aggregator','pokemon-sealed','mtg-sets']
o=io.BytesIO();Image.new('RGB',(180,240),(120,130,150)).save(o,'JPEG');JP=o.getvalue();os.makedirs('/tmp/sp',exist_ok=True)
FIX="(()=>{let a=7;Math.random=()=>{a=(a*16807)%2147483647;return a/2147483647};const D=Date,t0=1798300000000;const N=function(...x){return x.length?new D(...x):new D(t0)};N.now=()=>t0;N.parse=D.parse;N.UTC=D.UTC;N.prototype=D.prototype;window.Date=N})();"
STILL="*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}"
F=0
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        C=[]
        for html in(OLD,None):
            ctx,pg,errs=page(br,ph,True,INIT+FIX);ctx.route(re.compile(r'https://.*(webp|jpg|png)'),lambda r:r.fulfill(status=200,content_type='image/jpeg',body=JP))
            if html:ctx.route(re.compile(r'ck\.test/index\.html'),lambda r:r.fulfill(status=200,content_type='text/html',body=OLD))
            C.append((ctx,pg,errs))
        for h in R:
            for m in('light','dark'):
                S=[]
                for ctx,pg,errs in C:
                    if m=='light':pg.goto('about:blank');pg.goto(BASE+'#'+h.split('>>')[0]);pg.wait_for_timeout(3000);[(pg.evaluate(j),pg.wait_for_timeout(1500)) for j in h.split('>>')[1:]];pg.add_style_tag(content=STILL)
                    pg.evaluate("m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m;scrollTo(0,0)}",m);pg.wait_for_timeout(500)
                    a=pg.screenshot();pg.evaluate("scrollTo(0,700)");pg.wait_for_timeout(500);S.append((a,pg.screenshot()))
                for k in(0,1):
                    A,B=(Image.open(io.BytesIO(x[k])).convert('RGB') for x in S);d=ImageChops.difference(A,B).convert('L').point(lambda v:255 if v>12 else 0);bb=d.getbbox()
                    n=sum(d.histogram()[255:])
                    if n>60:
                        F+=1;print('DIFF','phone' if ph else 'desk',h[:60],m,'top' if not k else 'scrolled',n,bb);w=Image.new('RGB',(A.width*2+10,A.height));w.paste(A,(0,0));w.paste(B,(A.width+10,0));w.save(f"/tmp/sp/{'p' if ph else 'd'}_{re.sub('[^a-z0-9-]','',h)[:40]}_{m}_{k}.png")
        for i,(ctx,pg,errs) in enumerate(C):
            e=[x for x in errs if 'ERR_' not in x];
            if e:print('errors','new' if i else 'old',e[:2])
            ctx.close()
print('FAILS',F)
