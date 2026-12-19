# Dec 19 (JD stuck): a chat whose offers lapsed (48h) said "Make an offer to buy" but the button answered "Your request is still open".
# Now a request past 48 hours no longer blocks a new one: tapping Make an offer opens the offer sheet. Also: the deal page's rating hint
# shows until a star is picked (phone + desktop, light + dark)
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
now=int(time.time()*1000);H=36e5
W={'n':'Retro Corner','ini':'RC','ac':'#7a6','st':4}
TH=[{'id':201,'with':W,'about':{'t':'F-Zero','d':30,'href':'#g-snes-431','itemHref':'#g-snes-431','side':'have','label':'For sale','price':340,'open':False,'cond':''},'unread':0,'ts':now-72*H,
     'msgs':[{'from':'me','ts':now-74*H,'text':'Would you take $300?','offer':300,'kind':'offer'},{'from':'them','ts':now-72*H,'text':'Could you do $320?','counter':320}]}]
DL=[{'id':301,'role':'buyer','with':W,'item':{'t':'Tetris','href':'#g-gb-1','cond':''},'price':40,'step':3,'thread':None,'ts':now-5*H,'meet':None,'rated':0}]
INIT="try{localStorage.setItem('ck-threads',%s);localStorage.setItem('ck-deals',%s)}catch(e){}"%(json.dumps(json.dumps(TH)),json.dumps(json.dumps(DL)))
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in (True,False):
     for light in (True,False):
        ctx,pg,errs=page(b,phone,light,INIT);gfonts.use(pg)
        pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#messages-201',2500)
        eb=pg.evaluate("(()=>{const e=document.querySelector('#app .flr1');return e?e.innerText.replace(/\\s+/g,' ').slice(0,80):null})()")
        pg.evaluate("(()=>{const b=[...document.querySelectorAll('#app [data-mo]')].find(x=>x.offsetParent);b&&b.click()})()");pg.wait_for_timeout(900)
        r=pg.evaluate("[!document.getElementById('intm').hidden,(document.getElementById('toast')||{}).textContent||'']")
        print('phone' if phone else 'desk','light' if light else 'dark','flow',eb,'| sheet open',r[0],'| toast',r[1][:60])
        if not r[0] or 'still open' in r[1]:F+=1
        go(pg,'#deal-301',2200)
        h=pg.evaluate("(()=>{const e=document.querySelector('#app .rhint');if(!e)return null;const s=document.querySelector('#app .rstars').getBoundingClientRect(),q=e.getBoundingClientRect();return [e.textContent,getComputedStyle(e).color,Math.round(q.top-s.top),Math.round(q.left-s.right)]})()")
        pg.screenshot(path=f"/tmp/simp/rate_{'p' if phone else 'd'}{'l' if light else 'k'}.png")
        pg.evaluate("document.querySelector('#app [data-star=\"4\"]').click()");pg.wait_for_timeout(600)
        g=pg.evaluate("[!!document.querySelector('#app .rhint'),document.querySelector('#app [data-ds=done]').disabled]")
        print('  hint',h,'| after a star: hint',g[0],'finish disabled',g[1])
        if not h or g[0] or g[1]:F+=1
        F+=len([x for x in errs if 'ERR_FAILED' not in x]);ctx.close()
    b.close()
print('FAILS',F)
