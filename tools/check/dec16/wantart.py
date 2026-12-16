# Dec 16: a want with no photo shows the item's catalogue picture (no price card); open-price text smaller
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
now=int(time.time()*1000)
P=[{'id':now,'side':'bid','item':'g:snes:1887','href':'#g-snes-1887','title':'EarthBound','ltitle':'EarthBound','cat':'snes','cond':-1,'condName':'Any condition','price':0,'open':1,'note':'','days':30,'photos':0,'ts':now},
   {'id':now-5,'side':'bid','item':None,'href':'','title':'Old garden gnome','ltitle':'Old garden gnome','cat':'collectibles','cond':-1,'condName':'Any condition','price':0,'open':1,'note':'','days':30,'photos':0,'ts':now-5}]
INIT="try{localStorage.setItem('ck-posts',%s)}catch(e){}"%json.dumps(json.dumps(P))
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in [True,False]:
     for light in [True,False]:
        ctx,pg,errs=page(b,phone,light,INIT);gfonts.use(pg)
        pg.goto(BASE+'#me-posts');pg.wait_for_timeout(2500)
        H=pg.evaluate("[...document.querySelectorAll('.mypost a.mpt')].map(a=>[a.querySelector('b').textContent,a.getAttribute('href')])")
        for t,h in H:
            pg.goto(BASE+h);pg.wait_for_timeout(2500)
            r=pg.evaluate("(()=>{const v=[...document.querySelectorAll('.ppcar,.ppw,.cvbox')].find(e=>e.offsetParent);const pw=document.querySelector('.ppwant');const pb=[...document.querySelectorAll('.ppprice b')].find(e=>e.offsetParent);return {card:!!(pw&&pw.offsetParent),art:!!document.querySelector('.ppart svg,.ppart img,.ppart .pm,.ppart>*'),price:pb&&[pb.textContent,getComputedStyle(pb).fontSize]}})()")
            print(phone,light,t,r)
            if 'Earth' in t and (r['card'] or not r['art']):F+=1
            tag=('p' if phone else 'd')+('l' if light else 'k')+('e' if 'Earth' in t else 'g')
            pg.evaluate("scrollTo(0,0)");pg.wait_for_timeout(300);pg.screenshot(path=f'/tmp/ks/wa_{tag}.png')
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
