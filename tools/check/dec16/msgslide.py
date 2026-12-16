# Dec 16: Messages list -> conversation slides in; the back arrow slides it away to the right (and any page's back arrow does)
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
import time
now=int(time.time()*1000)
T=[]
for i,(n,t,h) in enumerate([('Gwen A.','A Boy and His Blob','#g-nes-1'),('Mike R.','California Games','#g-nes-50'),('Rosa V.','Twilight Zone','#pm-1'),('Sam T.','Attack from Mars','#pm-20'),('Luis G.','Halo 3','#g-x360-5')]):
    T.append({'id':now-i,'with':{'n':n,'ini':n[0]+n.split()[1][0],'ac':'#777','st':3},'about':{'t':t,'href':h,'itemHref':h,'side':'sell','label':'Buying','price':50,'open':False,'cond':''},'unread':1,'ts':now-i*1e8,'msgs':[{'from':'them','ts':now-i*1e8,'text':'Okay, that works.'}]})
SEED="try{localStorage.setItem('ck-threads',%s)}catch(e){}"%json.dumps(json.dumps(T))
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,True,light,SEED);gfonts.use(pg);cdp=ctx.new_cdp_session(pg);cdp.send('Animation.enable')
        tag='l' if light else 'd'
        pg.goto(BASE+'#home');pg.wait_for_timeout(1500);go(pg,'#messages',2500)
        h=pg.evaluate("(()=>{const a=[...document.querySelectorAll('#app a.thr')].find(x=>x.offsetParent);return a&&a.getAttribute('href')})()");print(tag,'thread',h)
        if not h:F+=1;ctx.close();continue
        cdp.send('Animation.setPlaybackRate',{'playbackRate':0.4})
        pg.evaluate("h=>[...document.querySelectorAll('#app a.thr')].find(x=>x.getAttribute('href')===h).click()",h)
        try:pg.wait_for_selector('#ckpushn',state='attached',timeout=3000);seen=True;pg.wait_for_timeout(250)
        except Exception:seen=False
        pg.screenshot(path=f'/tmp/ks/ms_{tag}_in.png');print('push',seen,pg.evaluate("location.hash"))
        if not seen:F+=1
        cdp.send('Animation.setPlaybackRate',{'playbackRate':1});pg.wait_for_timeout(2000)
        cdp.send('Animation.setPlaybackRate',{'playbackRate':0.4})
        pg.evaluate("document.querySelector('#app .crumb .back').click()")
        try:pg.wait_for_selector('#ckpushu.ckpop',state='attached',timeout=3000);seen=True;pg.wait_for_timeout(250)
        except Exception:seen=False
        pg.screenshot(path=f'/tmp/ks/ms_{tag}_out.png');cdp.send('Animation.setPlaybackRate',{'playbackRate':1});pg.wait_for_timeout(2000)
        h2=pg.evaluate("location.hash");print('pop',seen,h2,pg.evaluate("[!!document.getElementById('ckpushu'),!!document.getElementById('ckpushn'),getComputedStyle(document.querySelector('body>#app')).opacity]"))
        if not seen or h2!='#messages':F+=1
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
