# Dec 19 (JD: "1 unread but can't find it"): a chat in Done Deals with an unread message shows under Active (with its dot) until read;
# opening it keeps the list on Active; afterwards it goes back to Done Deals. Also the ⋯ on each row sits in its own column, centred
# top to bottom, clear of the time. Desktop 1150 / 1280, phone; light and dark. Pictures in /tmp/simp/uf_*.png
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
now=int(time.time()*1000);m=6e4;D=864e5
W=lambda n,i:{'n':n,'ini':i,'ac':'#7a6','st':3}
A=lambda t,side,price,href:{'t':t,'d':30,'href':href,'itemHref':href,'side':side,'label':'For sale' if side=='have' else 'Wanted','price':price,'open':False,'cond':''}
TH=[{'id':101,'with':W('Dana K.','DK'),'about':A('Tetris','have',675,'#g-gb-1'),'unread':0,'ts':now-2*D,'msgs':[{'from':'them','ts':now-2*D,'text':'Saw your listing at $675. Is it still there?'}]},
    {'id':102,'with':W('Ben H.','BH'),'about':A('The Legend of Zelda','have',500,'#g-nes-1'),'unread':0,'ts':now-2*D,'msgs':[{'from':'them','ts':now-2*D,'text':'Hi! I hear you have one'}]},
    {'id':103,'with':W('Retro Corner','RC'),'about':A('Basket: Super Nintendo','have',3900,'#basket-b1'),'unread':1,'ts':now-40*D,'msgs':[{'from':'them','ts':now-40*D,'text':'Thanks again, enjoy the games!'}]}]
INIT="try{localStorage.setItem('ck-threads',%s);localStorage.removeItem('ck-thrm')}catch(e){}"%json.dumps(json.dumps(TH))
ROWS="(()=>[...document.querySelectorAll('#app .thl a.thr')].filter(a=>a.offsetParent).map(a=>a.querySelector('.thx b').textContent.trim()+(a.querySelector('.thx b .dot')?'•':'')))()"
TAB="(()=>{const b=document.querySelector('#app .seg.arcsw>button.on');return b&&b.innerText.replace(/\\s+/g,' ').trim()})()"
GEO="""(()=>[...document.querySelectorAll('#app .thl a.thr')].filter(a=>a.offsetParent).map(a=>{const r=a.getBoundingClientRect(),m=a.querySelector('.thmore'),t=a.querySelector('.tht');if(!m)return null;const q=m.getBoundingClientRect(),u=t.getBoundingClientRect();return [Math.round((q.top+q.bottom)/2-(r.top+r.bottom)/2),Math.round(r.right-q.right),Math.round(q.left-u.right)]}))()"""
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for dev,w in (('d1150',1150),('d1280',1280),('phone',390)):
     for light in (True,False):
        ctx,pg,errs=page(b,dev=='phone',light,INIT);gfonts.use(pg)
        if dev!='phone':pg.set_viewport_size({'width':w,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#messages',2500)
        r=pg.evaluate(ROWS);g=pg.evaluate(GEO);tag=f"{dev} {'light' if light else 'dark'}"
        print(tag,'active',r,'| ⋯ centre off / right gap / gap to time',g)
        if 'Retro Corner•' not in r:F+=1
        if any(x is None or abs(x[0])>2 or x[2]<4 for x in g):F+=1
        pg.screenshot(path=f"/tmp/simp/uf_{dev}_{'l' if light else 'k'}.png")
        pg.evaluate("[...document.querySelectorAll('#app .thl a.thr')].find(a=>a.offsetParent&&a.textContent.includes('Retro Corner')).click()");pg.wait_for_timeout(1500)
        o=[pg.evaluate("location.hash"),pg.evaluate(TAB),pg.evaluate(ROWS) if dev!='phone' else '-']
        go(pg,'#messages',1500);a2=pg.evaluate(ROWS);t2=pg.evaluate(TAB)
        print('   opened',o,'| back to list',t2,a2,'badge',pg.evaluate("(document.querySelector('#tabbar [data-tab=messages]>i,#dtabs [data-tab=messages]>i')||{}).textContent"))
        if o[0]!='#messages-103' or (dev!='phone' and not str(o[1]).startswith('Active')) or 'Retro Corner' in ''.join(a2):F+=1
        F+=len([x for x in errs if 'ERR_FAILED' not in x]);errs and print(errs[:2]);ctx.close()
    b.close()
print('FAILS',F)
