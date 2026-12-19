# Dec 16: own post buttons on one row; phone + desktop, light + dark. (Dec 19) now Edit post + ⋯, and the ⋯ menu holds Cancel (red), See all my posts, Share
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
now=int(time.time()*1000)
P=[{'id':now,'side':'bid','item':None,'href':'','title':'The Legend of Zelda - Ocarina of Time','ltitle':'The Legend of Zelda - Ocarina of Time','cat':'games','cond':-1,'condName':'Any condition','price':55,'open':0,'note':'','days':30,'photos':0,'ts':now}]
INIT="try{localStorage.setItem('ck-posts',%s)}catch(e){}"%json.dumps(json.dumps(P))
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in [True,False]:
     for light in [True,False]:
        ctx,pg,errs=page(b,phone,light,INIT);gfonts.use(pg)
        pg.goto(BASE+'#me-posts');pg.wait_for_timeout(2500)
        h=pg.evaluate("(()=>{const m=document.querySelector('.mypost');if(!m)return null;const a=m.matches('a')?m:m.querySelector('a[href]');return a&&a.getAttribute('href')})()");print('href',h)
        if not h:print('no post');F+=1;ctx.close();continue
        pg.goto(BASE+h);pg.wait_for_timeout(2500)
        r=pg.evaluate("[...document.querySelectorAll('.ppacts .pamore')].filter(c=>c.offsetParent).map(c=>[...c.parentElement.children].filter(x=>x.offsetParent).map(x=>{const r=x.getBoundingClientRect();return [x.textContent,r.top|0,r.height|0]}))")
        print(phone,light,r)
        if not r or len(r[0])!=2 or len(set(x[1] for x in r[0]))!=1:F+=1
        pg.evaluate("[...document.querySelectorAll('.ppacts .pamore')].find(c=>c.offsetParent).scrollIntoView({block:'center'})");pg.wait_for_timeout(300)
        pg.evaluate("[...document.querySelectorAll('.ppacts .pamore')].find(c=>c.offsetParent).click()");pg.wait_for_timeout(300)
        m=pg.evaluate("(()=>{const m=[...document.querySelectorAll('.pamenu')].find(x=>!x.hidden);if(!m)return null;const r=m.getBoundingClientRect();return [[...m.children].map(x=>x.textContent),r.top>0&&r.bottom<=innerHeight,getComputedStyle(m.querySelector('.pmcan')).color]})()")
        print(' menu',m)
        if not m or m[0]!=['Cancel this post','See all my posts','Share'] or not m[1]:F+=1
        pg.screenshot(path='/tmp/ks/mb_%s%s.png'%('p' if phone else 'd','l' if light else 'k'))
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
