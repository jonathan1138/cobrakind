# Dec 21 (JD video: "still flashes" = after a swipe back lands, the picture underneath is swapped for the real page and the market sheet
# changed look: outline on, 1px shift). Swipe back to a market (docked and not docked), screenshot while the picture is still showing and
# after it is gone, and report how much differs. Usage: swapdiff.py [market] env L=light|dark
import sys,os,io;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops,ImageStat
MK=sys.argv[1] if len(sys.argv)>1 else '#games';LIGHT=os.environ.get('L','dark')=='light'
HOLD=r"""window.__hold=1;(()=>{const R=Element.prototype.remove;Element.prototype.remove=function(){if(window.__hold&&this.classList&&this.classList.contains('ckunder')&&this.style.opacity!=='0'){window.__held=this;document.body.classList.add('ckland');return}return R.call(this)}})()"""
IMGI="Object.defineProperty(window,'CK_IMG',{value:{base:'http://ck.test/testimg'},writable:false,configurable:false});try{localStorage.removeItem('ck-imgp')}catch(e){}"
F=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for docked in (True,False):
        ctx,pg,errs=page(b,True,LIGHT,IMGI if os.environ.get('IMG') else '');cdp=ctx.new_cdp_session(pg)
        T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
        pg.goto(BASE+'#home');pg.wait_for_timeout(1200);go(pg,MK,2500)
        if docked:pg.evaluate("scrollTo(0,document.documentElement.scrollHeight)");pg.wait_for_timeout(1500)
        pg.evaluate("(()=>{const a=document.querySelector('body>#app a[href^=\"#'+(window.__IT||'g-')+'\"]');a&&a.click()})()");pg.wait_for_timeout(2500)
        pg.evaluate(HOLD)
        T('touchStart',[{'x':6,'y':420}])
        for i in range(1,26):T('touchMove',[{'x':6+i*16,'y':420}]);pg.wait_for_timeout(16)
        T('touchEnd',[]);pg.wait_for_timeout(2200)
        P2="(()=>{const f=r=>{const p=document.querySelector(r+' #band.mpband .hotb.mpb');if(!p)return null;const sh=p.querySelector(':scope>.lfsh');const c=getComputedStyle(p),b=getComputedStyle(p,'::before'),a=getComputedStyle(p,'::after');const s=sh&&getComputedStyle(sh);return {sh:sh?[s.display,s.opacity,s.animationName,sh.getAttribute('style')]:null,before:[b.display,b.opacity,b.backgroundImage.slice(0,60),b.top,b.height],after:[a.content,a.opacity],sq:c.getPropertyValue('--sq'),br:c.borderRadius,bs:c.boxShadow.slice(0,80),filt:c.filter,op:c.opacity}};return {real:f('body>#app'),pic:f('.ckunder')}})()"
        if os.environ.get('V'):print(pg.evaluate("(()=>{const f=r=>{const R=[];document.querySelectorAll(r+' #band.mpband .hotb.mpb, '+r+' .hero, '+r+' .w.lfx, '+r).forEach(e=>{const b=e.getBoundingClientRect();R.push([e.className.slice(0,22),Math.round(b.top*100)/100,Math.round(b.left*100)/100,Math.round(b.height*100)/100])});return R};return {real:f('body>#app'),pic:f('.ckunder>#app'),sy:scrollY,ut:(document.querySelector('.ckunder>#app')||{style:{}}).style.top}})()"))
        P="(()=>{const p=document.querySelector('body>#app #band.mpband .hotb.mpb'),q=document.querySelector('.ckunder #band.mpband .hotb.mpb');const f=p=>{if(!p)return null;const c=getComputedStyle(p);return [p.className,p.getAttribute('style'),c.backgroundImage.slice(80,190)]};return {real:f(p),pic:f(q)}})()"
        if os.environ.get('V'):print(pg.evaluate(P))
        if os.environ.get('V'):print('ABOVE',pg.evaluate("(()=>{const R=[];document.querySelectorAll('body>#app *').forEach(e=>{const c=getComputedStyle(e);if(c.position!=='static'&&c.zIndex!=='auto'&&+c.zIndex>=1&&e.getClientRects().length){let p=e.parentElement,inCtx=false;while(p&&p.id!=='app'){const q=getComputedStyle(p);if((q.position!=='static'&&q.zIndex!=='auto')||q.transform!=='none'||+q.opacity<1||q.isolation==='isolate'||q.willChange.includes('transform')||q.filter!=='none'||q.contain.includes('paint')){inCtx=true;break}p=p.parentElement}if(!inCtx)R.push([e.tagName+'.'+String(e.className).slice(0,30),c.position,c.zIndex])}});return R})()"))
        if os.environ.get('V'):print('Z',pg.evaluate("(()=>{const a=document.getElementById('app'),u=window.__held;const c=getComputedStyle(a);return {app:[c.position,c.zIndex,c.backgroundColor,c.opacity],under:u?[getComputedStyle(u).zIndex,u.style.opacity,u.isConnected,[...document.body.children].indexOf(u),[...document.body.children].indexOf(a)]:null,body:document.body.className}})()"))
        if os.environ.get('V'):print('ART',pg.evaluate("(()=>{const f=r=>{const s=document.querySelector(r+' .mprecm svg, '+r+' .hasdrw svg');if(!s)return null;const ps=[...s.querySelectorAll('polygon,path,rect')].slice(0,4).map(e=>(e.getAttribute('fill')||'')+'|'+(e.getAttribute('points')||e.getAttribute('d')||'').slice(0,30));return [s.closest('.hasdrw')&&s.closest('.hasdrw').className,s.querySelectorAll('*').length,ps,[...s.querySelectorAll('[id]')].slice(0,3).map(e=>e.id),getComputedStyle(s).opacity,getComputedStyle(s.closest('.drwov')||s).opacity]};return {real:f('body>#app'),pic:f('.ckunder>#app')}})()"))
        held=pg.evaluate("!!window.__held");a=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')   # picture still on top
        pg.evaluate("(()=>{window.__hold=0;document.body.classList.remove('ckland');const u=window.__held;if(u)u.remove()})()");pg.wait_for_timeout(120)
        c=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
        d=ImageChops.difference(a,c).convert('L');box=d.point(lambda v:255 if v>24 else 0).getbbox();m=ImageStat.Stat(d).mean[0]
        n=sum(1 for v in d.getdata() if v>24)
        tag=f"{'docked' if docked else 'open'}-{'light' if LIGHT else 'dark'}"
        a.save(f'/tmp/ks/swap_{tag}_a.png');c.save(f'/tmp/ks/swap_{tag}_b.png');d.point(lambda v:min(255,v*6)).save(f'/tmp/ks/swap_{tag}_d.png')
        print(tag,'picture held',held,'changed pixels',n,'mean',round(m,2),'box',box)
        if n>1500:F.append((tag,n,box))
        ctx.close()
    b.close()
print('FAILS',len(F),F)
