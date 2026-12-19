# Dec 19: Edit on a Blotter row opens the post sheet over the Blotter (no trip to the market); saving keeps you on the Blotter
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
now=int(time.time()*1000)
posts=[{'id':now-10,'side':'bid','title':'The Legend of Zelda - A Link to the Past','price':230,'cat':'retro-video-games','href':'#g-snes-1887','item':'snes1887','condName':'Complete in box','cond':1,'days':'30 days','ts':now},
       {'id':now-20,'side':'sell','title':'Godzilla','price':11900,'cat':'pinball-machines','href':'#pm-6436','item':'pm6436','condName':'Excellent','cond':1,'days':'30 days','ts':now}]
INIT="try{localStorage.setItem('ck-posts',%s)}catch(e){}"%json.dumps(json.dumps(posts))
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone,light in ((True,True),(False,False)):
        ctx,pg,errs=page(b,phone,light,INIT);gfonts.use(pg)
        if not phone: pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(1200);pg.evaluate("location.hash='#me-posts'");pg.wait_for_timeout(2800)
        ids=pg.evaluate("[...document.querySelectorAll('[data-editpost]')].map(b=>b.dataset.editpost)")
        for k,pid in enumerate(ids[:2]):
            pg.evaluate(f"document.querySelector('[data-editpost=\"{pid}\"]').click()");pg.wait_for_timeout(1800)
            st=pg.evaluate("(()=>{const s=document.querySelector('#intm .sheet.post');const p=s&&s.querySelector('[data-f=price]');const btns=s?[...s.querySelectorAll('button')].map(b=>b.textContent.trim()).filter(t=>t&&t.length<30):[];return {hash:location.hash,sheet:!!s,price:p?p.value:null,title:s?(s.querySelector('h2')||{}).textContent:'',btns}})()")
            if k==0:print('sheet',st)
            ok1=st['hash']=='#me-posts' and st['sheet'] and st['price'] not in (None,'')
            newp=str(int(st['price'] or 0)+7)
            pg.evaluate(f"(()=>{{const i=document.querySelector('#intm .sheet.post [data-f=price]');i.value='{newp}';i.dispatchEvent(new Event('input',{{bubbles:true}}))}})()");pg.wait_for_timeout(300)
            pg.screenshot(path=f"/tmp/ks/edst_{'P' if phone else 'D'}_{k}.png")
            clicked=pg.evaluate("(()=>{const s=document.querySelector('#intm .sheet.post');const b=[...s.querySelectorAll('button')].find(b=>/^Save changes/i.test(b.textContent.trim()));if(!b)return null;b.click();return b.textContent.trim()})()")
            pg.wait_for_timeout(2200)
            # close a confirmation pop-up if one shows
            after=pg.evaluate("(()=>({hash:location.hash,pop:!!document.querySelector('#intm:not([hidden]) .sheet'),popt:(document.querySelector('#intm:not([hidden]) .sheet h2')||{}).textContent||'',saved:JSON.parse(localStorage.getItem('ck-posts')||'[]').map(p=>p.price),rows:[...document.querySelectorAll('#app .mypost b.mpp')].map(b=>b.textContent.trim())}))()")
            ok=ok1 and clicked and after['hash']=='#me-posts' and int(newp) in after['saved'] and any(abs(int(r.replace('$','').replace(',',''))-int(newp))<=5 for r in after['rows'])
            F+=0 if ok else 1
            print('phone' if phone else 'desk',k,'save=',clicked,after,'OK' if ok else 'FAIL')
            pg.evaluate("(()=>{const x=document.querySelector('#intm:not([hidden]) [data-close]');if(x)x.click()})()");pg.wait_for_timeout(600)
        print([e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
    b.close()
print('FAILS',F)
