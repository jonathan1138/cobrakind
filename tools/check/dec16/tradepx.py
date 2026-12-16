# Dec 16: trade rows say your side; price in the other side's colour; Following + Done Deals tables on white
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
now=int(time.time()*1000)
it=lambda t,v:{'ref':'g:snes:1887','t':t,'v':v,'c':1}
TR=[{'id':now,'dir':'in','with':{'n':'Gwen A.','ini':'GA','ac':'#888','st':4},'post':{'key':'x1','t':'EarthBound','href':'#post-x1','itemHref':'#g-snes-1887','side':'sell','price':400},'give':[it('EarthBound',400)],'get':[it('Zelda',220),it('Mario',183)],'cash':0,'msg':'hi','status':'pending','hist':[],'ts':now},
    {'id':now-1,'dir':'out','with':{'n':'Priya S.','ini':'PS','ac':'#888','st':4},'post':{'key':'x2','t':'Chrono Trigger','href':'#post-x2','itemHref':'#g-snes-1887','side':'offer','price':425},'give':[it('Zelda',230)],'get':[it('Chrono Trigger',425)],'cash':0,'msg':'hi','status':'pending','hist':[],'ts':now}]
INIT="try{localStorage.setItem('ck-trades',%s);localStorage.setItem('ck-follows',%s)}catch(e){}"%(json.dumps(json.dumps(TR)),json.dumps(json.dumps(['Noah P.','Rosa V.'])))
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,False,light,INIT);gfonts.use(pg);pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#me-deals');pg.wait_for_timeout(2500)
        r=pg.evaluate("[...document.querySelectorAll('.trrowd')].map(a=>[a.querySelector('.trside')&&a.querySelector('.trside').textContent,a.querySelector('.trpx').className,getComputedStyle(a.querySelector('.trpx')).color])");print('trades',r)
        if len(r)<2:F+=1
        pg.screenshot(path=f'/tmp/ks/trd_{"l" if light else "d"}.png')
        for h in ['me-following','me-posts']:
            pg.goto(BASE+'#'+h);pg.wait_for_timeout(1800)
            if h=='me-posts':
                pg.evaluate("const b=[...document.querySelectorAll('button,a')].find(x=>/Done Deals/.test(x.textContent));if(b)b.click()");pg.wait_for_timeout(900)
            print(h,pg.evaluate("(()=>{const e=document.querySelector('.pbody .rlist,.pbody .arct');return e?getComputedStyle(e).backgroundColor:null})()"))
            pg.screenshot(path=f'/tmp/ks/trd_{h}_{"l" if light else "d"}.png')
        F+=len([e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    b.close()
print('FAILS',F)
