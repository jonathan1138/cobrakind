# Dec 19 (JD): remove a chat from its ⋯ (Remove chat), find it under the Removed tab, Restore brings it back. Phone + desktop, light.
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
now=int(time.time()*1000);m=6e4
W=lambda n,i:{'n':n,'ini':i,'ac':'#7a6','st':3}
A=lambda t,side,price,href:{'t':t,'d':30,'href':href,'itemHref':href,'side':side,'label':'For sale' if side=='have' else 'Wanted','price':price,'open':False,'cond':''}
TH=[{'id':101,'with':W('Dana K.','DK'),'about':A('Namco Museum','have',32,'#g-snes-1674'),'unread':1,'ts':now-m,'msgs':[{'from':'them','ts':now-m,'text':'Still want it?'}]},
    {'id':102,'with':W('Rosa V.','RV'),'about':A('Gorgar','want',2750,'#pm-1062'),'unread':1,'ts':now-2*m,'msgs':[{'from':'them','ts':now-2*m,'text':'I have one'}]},
    {'id':103,'with':W('Ben H.','BH'),'about':A('F-Zero','have',340,'#g-snes-431'),'unread':0,'ts':now-3*m,'msgs':[{'from':'them','ts':now-3*m,'text':'Hi'}]}]
INIT="try{localStorage.setItem('ck-threads',%s);localStorage.removeItem('ck-thrm')}catch(e){}"%json.dumps(json.dumps(TH))
CNT="(()=>[...document.querySelectorAll('#app .seg.arcsw>button')].map(b=>b.innerText.replace(/\\s+/g,' ').trim()).join(' | '))()"
ROWS="(()=>[...document.querySelectorAll('#app .thl a.thr')].filter(a=>a.offsetParent).map(a=>a.querySelector('.thx b').textContent))()"
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in (True,False):
        ctx,pg,errs=page(b,phone,True,INIT);gfonts.use(pg)
        pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#messages',2500)
        badge0=pg.evaluate("(document.querySelector('#tabbar [data-tab=messages]>i')||{}).textContent")
        print('phone' if phone else 'desk','start',pg.evaluate(CNT),pg.evaluate(ROWS),'badge',badge0)
        pg.evaluate("[...document.querySelectorAll('#app [data-thmore]')].find(x=>x.offsetParent&&x.dataset.thmore==='102').click()");pg.wait_for_timeout(400)
        pg.screenshot(path=f"/tmp/simp/rm_{'p' if phone else 'd'}_menu.png")
        h0=pg.evaluate("location.hash")
        pg.evaluate("document.querySelector('.thmenu button').click()");pg.wait_for_timeout(900)
        r=pg.evaluate(ROWS);c=pg.evaluate(CNT);badge=pg.evaluate("(document.querySelector('#tabbar [data-tab=messages]>i')||{}).textContent")
        print('  removed: hash',h0,'->',pg.evaluate("location.hash"),c,r,'badge',badge)
        if 'Rosa V.' in r or 'Removed 1' not in c or h0!=pg.evaluate("location.hash"):F+=1
        pg.evaluate("[...document.querySelectorAll('#app [data-arc=\"msgs:rm\"]')][0].click()");pg.wait_for_timeout(800)
        r=pg.evaluate(ROWS);print('  removed tab',r);pg.screenshot(path=f"/tmp/simp/rm_{'p' if phone else 'd'}_tab.png")
        if r!=['Rosa V.']:F+=1
        pg.evaluate("document.querySelector('#app [data-threst]').click()");pg.wait_for_timeout(800)
        r=pg.evaluate(ROWS);c=pg.evaluate(CNT);print('  restored',c,r)
        if 'Rosa V.' not in r or 'Removed 0' not in c:F+=1
        F+=len([x for x in errs if 'ERR_FAILED' not in x]);errs and print(errs[:2]);ctx.close()
    b.close()
print('FAILS',F)
