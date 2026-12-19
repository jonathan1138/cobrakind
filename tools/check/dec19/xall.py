# Dec 19: Collapse all / Expand all beside Active | Done Deals on the Blotter and Messages
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
now=int(time.time()*1000)
posts=[{'id':now-10,'side':'bid','title':'Mega Man 2','price':140,'cat':'retro-video-games','href':'#g-nes-334','item':'nes334','condName':'Complete in box','cond':1,'days':'30 days','ts':now},
       {'id':now-20,'side':'sell','title':'Contra','price':90,'cat':'retro-video-games','href':'#g-nes-100','item':'nes100','condName':'Complete in box','cond':1,'days':'30 days','ts':now}]
INIT="try{localStorage.setItem('ck-posts',%s)}catch(e){}"%json.dumps(json.dumps(posts))
INIT+=r"""try{const now=Date.now(),m=6e4;const W=(n,ini)=>({n,ini,ac:'#7a6',st:3});const A=(t,side,label,price,href)=>({t,d:30,href,itemHref:href,side,label,price,open:false,cond:''});
localStorage.setItem('ck-threads',JSON.stringify([{id:101,with:W('Dana K.','DK'),about:A('Namco Museum','have','For sale',32,'#g-snes-1674'),unread:0,ts:now-m,msgs:[{from:'them',ts:now-m,text:'Still have it?'}]},
{id:102,with:W('Rosa V.','RV'),about:A('Gorgar','want','Wanted',2750,'#pm-1062'),unread:1,ts:now-2*m,msgs:[{from:'them',ts:now-2*m,text:'I have one'}]}]))}catch(e){}"""
S="(()=>{const b=document.querySelector('#app .xarow>.xall');const D=[...document.querySelectorAll('#app details.pcol,#app details.thg')];return {btn:b?b.textContent:null,n:D.length,open:D.filter(d=>d.open).length}})()"
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone,light in ((True,True),(False,False)):
        ctx,pg,errs=page(b,phone,light,INIT);gfonts.use(pg)
        if not phone: pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(1000)
        for route in ('#me-posts','#messages'):
            pg.evaluate(f"location.hash='{route}'");pg.wait_for_timeout(4000)
            a=pg.evaluate(S)
            if not a['btn']: F+=1;print('no button on',route,a,pg.evaluate("[!!document.querySelector('#app .seg.arcsw'),document.querySelectorAll('#app details').length,[...document.querySelectorAll('#app details')].map(d=>d.className).slice(0,4)]"));continue
            pg.evaluate("document.querySelector('#app .xarow>.xall').click()");pg.wait_for_timeout(500);c=pg.evaluate(S)
            pg.screenshot(path=f"/tmp/ks/xall_{route[1:]}_{'P' if phone else 'D'}.png")
            pg.evaluate("document.querySelector('#app .xarow>.xall').click()");pg.wait_for_timeout(500);d=pg.evaluate(S)
            pg.evaluate("document.querySelector('#app .xarow>.xall').click()");pg.wait_for_timeout(500)
            pg.evaluate("location.hash='#home'");pg.wait_for_timeout(1200);pg.evaluate(f"location.hash='{route}'");pg.wait_for_timeout(2500);e=pg.evaluate(S)
            ok=a['btn']=='Collapse all' and a['n']>=2 and c['open']==0 and c['btn']=='Expand all' and d['open']==d['n'] and d['btn']=='Collapse all' and e['open']==0
            F+=0 if ok else 1
            print('phone' if phone else 'desk',route,'start',a,'collapsed',c,'expanded',d,'kept closed',e,'OK' if ok else 'FAIL')
        print([x for x in errs if 'ERR_FAILED' not in x][:3]);ctx.close()
    b.close()
print('FAILS',F)
