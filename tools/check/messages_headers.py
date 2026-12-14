import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
import time
now=int(time.time()*1000)
T=[]
for i,(n,t,h) in enumerate([('Gwen A.','A Boy and His Blob','#g-nes-1'),('Mike R.','California Games','#g-nes-50'),('Rosa V.','Twilight Zone','#pm-1'),('Sam T.','Attack from Mars','#pm-20'),('Luis G.','Halo 3','#g-x360-5')]):
    T.append({'id':now-i,'with':{'n':n,'ini':n[0]+n.split()[1][0],'ac':'#777','st':3},'about':{'t':t,'href':h,'itemHref':h,'side':'sell','label':'Buying','price':50,'open':False,'cond':''},'unread':1,'ts':now-i*1e8,'msgs':[{'from':'them','ts':now-i*1e8,'text':'Okay, that works.'}]})
SEED="try{localStorage.setItem('ck-threads',%s)}catch(e){}"%json.dumps(json.dumps(T))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for LT in [True,False]:
        ctx,pg,errs=page(b,True,LT,SEED);pg.goto(BASE+'#messages');pg.wait_for_timeout(3000)
        print(LT,pg.evaluate("[...document.querySelectorAll('.arcsw button')].map(b=>b.innerText.replace(/\\n/g,' ')).join(' | ')"))
        pg.screenshot(path='/tmp/ks/msg_%s.png'%('l' if LT else 'k'));print([e for e in errs if 'ERR_FAILED' not in e][:2]);ctx.close()
