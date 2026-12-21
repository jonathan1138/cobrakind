# Dec 20: a shelf row scrolled sideways keeps its place in the slide picture (forward) and in the swipe-back picture,
# even when shelves above it are off the screen (the copy empties those)
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,'');gfonts.use(pg);cdp=ctx.new_cdp_session(pg)
    T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
    pg.goto(BASE+'#home');pg.wait_for_timeout(1200);go(pg,'#games',3000)
    info=pg.evaluate("""()=>{const sh=[...document.querySelectorAll('body>#app .mprecm')].filter(s=>s.querySelector('.bkexsc')&&s.querySelector('.bkexsc').scrollWidth>s.querySelector('.bkexsc').clientWidth+200);
      return {n:document.querySelectorAll('body>#app .mprecm').length,ok:sh.length,idx:sh.map(s=>[...document.querySelectorAll('body>#app .mprecm')].indexOf(s))}}""")
    print('shelves',info)
    k=info['idx'][-1] if info['idx'] else -1
    if k<2: print('need a deep shelf');F+=1
    else:
        pg.evaluate(f"""()=>{{const s=document.querySelectorAll('body>#app .mprecm')[{k}];s.scrollIntoView({{block:'center'}})}}""");pg.wait_for_timeout(600)
        pg.evaluate(f"""()=>{{const s=document.querySelectorAll('body>#app .mprecm')[{k}].querySelector('.bkexsc');s.scrollLeft=320}}""");pg.wait_for_timeout(500)
        before=pg.evaluate(f"""()=>{{const s=document.querySelectorAll('body>#app .mprecm')[{k}];const r=s.getBoundingClientRect();const a=[...document.querySelectorAll('body>#app .mprecm')].filter(x=>x.getBoundingClientRect().bottom<-120).length;
           const sc=s.querySelector('.bkexsc');const c=[...sc.children].find(c=>{{const q=c.getBoundingClientRect();return q.left>=0&&q.left<200}});const l=c&&c.querySelector('a[href^="#"]');const q=(l||c).getBoundingClientRect();return {{sl:sc.scrollLeft,above:a,x:q.left+q.width/2,y:q.top+20,href:l&&l.getAttribute('href')}}}}""")
        print('before',before)
        if before['above']<1: print('no shelf off screen above');F+=1
        pg.mouse.click(before['x'],before['y']);pg.wait_for_timeout(90)
        mid=pg.evaluate(f"""()=>{{const u=document.getElementById('ckpushu');if(!u)return null;const s=u.querySelectorAll('.mprecm')[{k}];const sc=s&&s.querySelector('.bkexsc');return {{sl:sc?sc.scrollLeft:-1,hash:location.hash}}}}""")
        print('slide picture',mid)
        if not mid or abs(mid['sl']-before['sl'])>2:F+=1
        pg.wait_for_timeout(1500);h=pg.evaluate('location.hash');print('now',h)
        T('touchStart',[{'x':6,'y':420}])
        for i in range(1,12):T('touchMove',[{'x':6+i*14,'y':420}]);pg.wait_for_timeout(16)
        pg.wait_for_timeout(150)
        bk=pg.evaluate(f"""()=>{{const u=document.querySelector('.ulapp:not(body>#app)');const R=document.querySelector('body>#app');const all=[...document.querySelectorAll('.ulapp')].filter(e=>e!==R);const x=all.map(n=>{{const s=n.querySelectorAll('.mprecm')[{k}];const sc=s&&s.querySelector('.bkexsc');return sc?sc.scrollLeft:-1}});return x}}""")
        print('swipe-back picture',bk)
        if not bk or max(bk)<before['sl']-2:F+=1
        T('touchEnd',[]);pg.wait_for_timeout(1500)
        af=pg.evaluate(f"""()=>{{const s=document.querySelectorAll('body>#app .mprecm')[{k}];return [location.hash,s&&s.querySelector('.bkexsc').scrollLeft]}}""");print('after',af)
    F+=len([x for x in errs if 'ERR_FAILED' not in x]);print(errs[:3]);ctx.close();b.close()
print('FAILS',F)
