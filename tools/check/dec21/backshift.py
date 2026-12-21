# Dec 21 (JD video 07:46: "a shift when we swipe back"): ~0.6s after landing back on a market with its sheet docked and its list scrolled,
# the list jumped ~52px. iPhone Safari has no scroll anchoring, so anything above the visible part that changes height moves what you see.
# Emulates Safari (overflow-anchor:none everywhere), scrolls the docked list, opens an item, swipes back, and tracks a reference
# element's position each frame for 2.5s. Reports any move and which sections changed height. Usage: backshift.py [market] [listY]
import sys,os;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
MK=sys.argv[1] if len(sys.argv)>1 else '#modern';LY=int(sys.argv[2]) if len(sys.argv)>2 else 700
NOANCHOR="addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='*{overflow-anchor:none!important}';document.head.appendChild(s)});"
SC="(()=>{const p=document.querySelector('body>#app #band.mpband .hotb.mpb');if(!p)return null;const L=[p,...p.querySelectorAll('*')].filter(e=>{const c=getComputedStyle(e);return /(auto|scroll)/.test(c.overflowY)&&e.scrollHeight>e.clientHeight+4});return L[0]||null})()"
TRACK=r"""(SC)=>{window.__bs=[];let on=0,t0=0,ref=null,sc=null;
 const secs=()=>sc?[...sc.querySelectorAll(':scope section, :scope .mprecm, :scope h3, :scope .mpshelf, :scope > *')].slice(0,80):[];
 /* measured after the frame is painted (a timer queued from the frame), so a correction made in that frame counts */
 const f=t=>{setTimeout(()=>m(t),0);if(!on||t-t0<2500)requestAnimationFrame(f)};
 const m=t=>{if(on){if(!sc||!sc.isConnected){sc=eval(SC);ref=null}
   if(sc&&!ref){const r0=sc.getBoundingClientRect();ref=[...sc.querySelectorAll('h2,h3,b,.mprh')].find(e=>{const r=e.getBoundingClientRect();return r.top>r0.top+40&&r.top<r0.bottom-40})||null}
   const u=document.querySelector('.ckunder:not([style*="opacity: 0"])');
   __bs.push([Math.round(t-t0),sc?Math.round(sc.scrollTop):null,ref?Math.round(ref.getBoundingClientRect().top*10)/10:null,ref?ref.textContent.trim().slice(0,22):'',u?1:0,secs().map(e=>Math.round(e.getBoundingClientRect().height)).join(',')])}};requestAnimationFrame(f);
 addEventListener('touchend',()=>{on=1;t0=performance.now()},{capture:true,once:true})}"""
F=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    IMGI="Object.defineProperty(window,'CK_IMG',{value:{base:'http://ck.test/testimg'},writable:false,configurable:false});try{localStorage.removeItem('ck-imgp')}catch(e){}"
    ctx,pg,errs=page(b,True,False,NOANCHOR+(IMGI if os.environ.get('IMG') else ''));cdp=ctx.new_cdp_session(pg)
    if os.environ.get('IMG'):
        import io,time
        from PIL import Image
        buf=io.BytesIO();Image.new('RGB',(360,420),(120,90,60)).save(buf,'WEBP');BODY=buf.getvalue();DL=float(os.environ.get('DELAY','0'))
        def fake(route):
            u=route.request.url
            if u.endswith('_ok.webp') or '/testimg/' in u:
                if DL:time.sleep(DL)
                route.fulfill(status=200,body=BODY,headers={'content-type':'image/webp'})
            else:route.continue_()
        pg.route('**/testimg/**',fake)
    T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
    pg.goto(BASE+'#home');pg.wait_for_timeout(1200);go(pg,MK,3000)
    pg.evaluate("scrollTo(0,document.documentElement.scrollHeight)");pg.wait_for_timeout(1200)
    ok=pg.evaluate("(y)=>{const s="+SC+";if(!s)return 'no scroller';s.scrollTop=y;return [s.className,s.scrollTop,s.scrollHeight]}",LY);print('list',ok);pg.wait_for_timeout(1500)
    pg.evaluate("(()=>{const s="+SC+";const r=s.getBoundingClientRect();const a=[...s.querySelectorAll('a[href^=\"#g-\"]')].find(a=>{const q=a.getBoundingClientRect();return q.top>r.top+20&&q.bottom<r.bottom-20});a&&a.click()})()");pg.wait_for_timeout(2500)
    print('on',pg.evaluate("location.hash"))
    pg.evaluate(TRACK,SC)
    if os.environ.get('TRAP'):pg.evaluate(r'''()=>{window.__trap=[];const d=Object.getOwnPropertyDescriptor(Element.prototype,'scrollTop');Object.defineProperty(Element.prototype,'scrollTop',{get(){return d.get.call(this)},set(v){if(this.classList&&this.classList.contains('mppanel')&&!this.closest('.ckunder'))__trap.push([Math.round(performance.now()),Math.round(v),(new Error().stack||'').split('\n').slice(2,6).map(x=>x.trim().replace(/http:\/\/ck.test\/index.html:/,'L')).join(' < ')]);d.set.call(this,v)},configurable:true})}''')
    T('touchStart',[{'x':6,'y':420}])
    for i in range(1,26):T('touchMove',[{'x':6+i*16,'y':420}]);pg.wait_for_timeout(16)
    T('touchEnd',[])
    if os.environ.get('INJECT'):
        pg.wait_for_timeout(int(os.environ.get('INJECT')))
        print('inject',pg.evaluate("(()=>{const s="+SC+";if(!s)return 'no list';const d=document.createElement('div');d.style.height='52px';s.insertBefore(d,s.firstElementChild);return 'added 52px at top, scrollTop '+s.scrollTop})()"))
    pg.wait_for_timeout(3000)
    r=pg.evaluate("__bs");prev=None
    if os.environ.get('ALL'):
        for x in r:
            if int(os.environ['ALL'])-40<=x[0]<=int(os.environ['ALL'])+120:print('F',x[:5])
    for x in r:
        k=(x[1],x[2],x[4])
        if k!=prev:print(x[:5],x[5][:140]);prev=k
    pos=[x for x in r if x[2] is not None and x[4]==0]
    if pos:
        mv=max(p[2] for p in pos)-min(p[2] for p in pos);print('reference moved',round(mv,1),'px after the picture went')
        if mv>1:F.append(('moved',mv))
    if os.environ.get('TRAP'):
        seen=set()
        for t in pg.evaluate("__trap"):
            if t[2] not in seen:seen.add(t[2]);print('SET',t)
    print('now',pg.evaluate("location.hash"));ctx.close();b.close()
print('FAILS',len(F),F)
