# Dec 16: Blotter / Deals section cards have a grey header band (edge to edge), white content; phone + desktop, light + dark
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
now=int(time.time()*1000)
P=[{'id':now,'side':'bid','item':'g:snes:1887','href':'#g-snes-1887','title':'EarthBound','ltitle':'Wanted: EarthBound','cat':'snes','cond':-1,'condName':'Any condition','price':120,'open':0,'note':'','days':30,'photos':0,'ts':now},
   {'id':now-1,'side':'sell','item':'g:snes:1674','href':'#g-snes-1674','title':'Zelda','ltitle':'For sale: Zelda','cat':'snes','cond':2,'condName':'Good','price':137,'open':0,'note':'','days':30,'photos':0,'ts':now-1}]
INIT="try{localStorage.setItem('ck-posts',%s)}catch(e){}"%json.dumps(json.dumps(P))
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in [True,False]:
     for light in [True,False]:
        ctx,pg,errs=page(b,phone,light,INIT);gfonts.use(pg)
        if not phone:pg.set_viewport_size({'width':1280,'height':900})
        tag=('p' if phone else 'd')+('l' if light else 'k')
        for h in ['me-posts','me-deals']:
            pg.goto(BASE+'#'+h);pg.wait_for_timeout(2500)
            r=pg.evaluate("(()=>{const d=[...document.querySelectorAll('details.pcard.pcol')].find(x=>x.offsetParent);if(!d)return null;const s=d.querySelector('summary'),dr=d.getBoundingClientRect(),sr=s.getBoundingClientRect();return [getComputedStyle(s).backgroundColor,getComputedStyle(d).backgroundColor,Math.round(sr.left-dr.left),Math.round(dr.right-sr.right),Math.round(sr.top-dr.top)]})()")
            print(tag,h,r)
            if not r or r[0]==r[1] or r[2]>2 or r[3]>2 or r[4]>2:F+=1
            pg.screenshot(path=f'/tmp/ks/sh_{tag}_{h}.png')
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
