# Dec 20 night (JD: "full audit of every field and keyboard interaction"): on a phone with a simulated iPhone keyboard
# (visualViewport shrinks by 336px; KBOFF=<px> also simulates iOS shifting the screen), crawl the app's pages and every
# pop-up their buttons open (and one level of buttons inside each pop-up, like "Add a title or note"), focus every text
# field found, and check: the field ends up comfortably inside what you can see above the keyboard (top >= visible top + 4,
# its first ~96px <= keyboard top - 20), it keeps focus, and its pop-up is still open. Each distinct field is checked once.
# Usage: python3 kbkeep.py [routes...]   env KBOFF=0|150, LIMIT=max openers per page
import sys,os,json,time
sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
from playwright.sync_api import sync_playwright
SEED=open('/home/claude/cobrakind/tools/check/chat/flow_shots.py').read().split('SEED=r"""')[1].split('"""')[0]
OFF=int(os.environ.get('KBOFF','0'));KB=336;LIMIT=int(os.environ.get('LIMIT','40'))
FAKE=r"""(()=>{const et=new EventTarget();window.__kb={h:0,off:0};
const fv={get width(){return innerWidth},get height(){return innerHeight-__kb.h},get offsetTop(){return __kb.off},get offsetLeft(){return 0},
 get pageTop(){return scrollY+__kb.off},get pageLeft(){return 0},get scale(){return 1},
 addEventListener:(...a)=>et.addEventListener(...a),removeEventListener:(...a)=>et.removeEventListener(...a),dispatchEvent:e=>et.dispatchEvent(e)};
try{Object.defineProperty(window,'visualViewport',{get:()=>fv,configurable:true})}catch(e){}
const TXT=e=>!!e&&(e.tagName==='TEXTAREA'||e.isContentEditable||(e.tagName==='INPUT'&&!/^(checkbox|radio|range|button|submit|reset|file|color|image|hidden)$/i.test(e.type)));
document.addEventListener('focusin',e=>{if(!TXT(e.target)||__kb.h)return;setTimeout(()=>{if(!TXT(document.activeElement))return;__kb.h=%d;__kb.off=%d;et.dispatchEvent(new Event('resize'));if(__kb.off)et.dispatchEvent(new Event('scroll'))},120)},true);
document.addEventListener('focusout',()=>setTimeout(()=>{if(!TXT(document.activeElement)&&__kb.h){__kb.h=0;__kb.off=0;et.dispatchEvent(new Event('resize'))}},60),true);
})();"""%(KB,OFF)
ROUTES=sys.argv[1:] or ['#home','#welcome','#search','#games','#p-atari2600','#g-snes-431','#g-snes-1674','#pinball','#pokemon','#mtg','#funko','#cars','#phones','#jobs',
 '#baskets','#basket-mystuff','#basket-b1','#basket-w1','#basket-lot1','#collections','#coll-mystuff','#watchlist','#messages','#messages-105','#deal-9001',
 '#me','#me-posts','#me-deals','#me-favorites','#me-saved','#m-items','#m-aggregator','#new-market','#post-16vl4ci','#admin','#admin-images','#u-ava-r']
OPEN="#intm:not([hidden]),#ckask:not([hidden]),#l2m:not([hidden]),.dsbg:not(.ckclosing)"
FIELDS=r"""(scope)=>{const T=e=>e.tagName==='TEXTAREA'||(e.tagName==='INPUT'&&!/^(checkbox|radio|range|button|submit|reset|file|color|image|hidden)$/i.test(e.type));
 const R=scope?document.querySelector(scope):document.getElementById('app');if(!R)return[];
 return [...R.querySelectorAll('input,textarea')].filter(e=>T(e)&&!e.readOnly&&!e.disabled&&e.id!=='cmsg'&&!e.closest('.cbar')&&e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden'&&!e.closest('.ckunder,.ulapp,.ckpushl,.ckclosing'))
  .map((e,i)=>{e.dataset.kbk=i;const sh=e.closest('.sheet,.dsheet');return {i,sig:[location.hash.split('-')[0],(sh&&sh.className.split(' ').slice(0,3).join('.'))||'page',e.id||'',e.name||'',e.placeholder||'',e.type,e.getAttribute('data-f')||''].join('|'),
   lab:(e.id?'#'+e.id:'')+' '+(e.placeholder||e.getAttribute('aria-label')||'').slice(0,40)}})}"""
CHECK=r"""async (i)=>{const e=document.querySelector('[data-kbk="'+i+'"]');if(!e)return {err:'gone'};
 const ov=e.closest('.modal,.dsbg');e.scrollIntoView({block:'center'});await new Promise(r=>setTimeout(r,60));
 /* a finger tap: the field is where it was drawn; then wait for the keyboard and the app to settle */
 e.focus({preventScroll:true});await new Promise(r=>setTimeout(r,1250));
 const V=visualViewport,top0=V.offsetTop,bot=V.offsetTop+V.height;let top=top0;
 if(!ov){const hd=document.querySelector('body>header');if(hd){const r=hd.getBoundingClientRect();if(r.bottom>top&&r.top<=top+2)top=r.bottom}}
 const r=e.getBoundingClientRect(),fh=Math.min(r.height,96),kb=window.__kb.h;
 const out={top:Math.round(r.top),bot:Math.round(r.top+fh),vis:[Math.round(top),Math.round(bot)],focus:document.activeElement===e,open:ov?(!ov.hidden&&ov.isConnected&&!ov.classList.contains('ckclosing')):null,kb,ckkb:ov?ov.classList.contains('ckkb'):null};
 out.ok=kb>0&&out.focus&&out.open!==false&&r.top>=top+4&&r.top+fh<=bot-20;
 e.blur();await new Promise(r=>setTimeout(r,250));return out}"""
OPENERS=r"""(scope)=>{const R=scope?document.querySelector(scope):document.getElementById('app');if(!R)return[];const seen=new Set(),L=[];
 for(const e of R.querySelectorAll('button,[role=button],summary,a:not([href]),label,[data-tab]')){if(!e.getClientRects().length||e.disabled)continue;if(e.closest('.ckunder,.ulapp,.ckpushl,.ckclosing'))continue;
  const da=[...e.attributes].map(a=>a.name).filter(n=>n.startsWith('data-')&&n!=='data-kbk'&&n!=='data-kbo');const t=(e.textContent||'').trim().slice(0,24);
  if(/^(delete|remove|log ?out|sign out|reset|clear all|archive|cancel deal)/i.test(t))continue;
  const k=(da[0]||e.className||e.tagName)+'|'+(da.length?'':t);if(seen.has(k))continue;seen.add(k);e.dataset.kbo=L.length;L.push({n:L.length,k,t})}return L}"""
F=[];done=set();N=0;log=open('/tmp/bk/kbkeep.log','w')
def P(*a):
    s=' '.join(str(x) for x in a);print(s);log.write(s+'\n');log.flush()
def test_fields(pg,scope,where):
    global N
    for f in pg.evaluate(FIELDS,scope):
        if f['sig'] in done:continue
        done.add(f['sig']);N+=1
        try:r=pg.evaluate(CHECK,f['i'])
        except Exception as ex:r={'err':str(ex)[:80]}
        if not r.get('ok'):F.append((where,f['lab'],r));P('FAIL',where,f['lab'],r)
        else:P('ok  ',where,f['lab'],r['top'],r['bot'],r['vis'])
def anyopen(pg):return pg.evaluate("s=>[...document.querySelectorAll(s)].map(e=>e.id||e.className).join(',')",OPEN)
def closeall(pg):
    pg.evaluate("""()=>{const a=document.activeElement;if(a&&a.blur)a.blur();document.querySelectorAll('#intm,#ckask,#l2m').forEach(m=>{const x=m.querySelector('[data-close]');if(!m.hidden){if(x)x.click();m.hidden=true}});document.querySelectorAll('.dsbg').forEach(e=>e.remove())}""");pg.wait_for_timeout(250)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(br,True,False,SEED+FAKE)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1200)
    t0=time.time()
    AUTO=os.environ.get('AUTOLINK')=='1';seenR=set(ROUTES);pref={}
    def pk(h):
        import re as _r
        return _r.sub(r'[-/][^-/]*\d.*$','',h)[:18]
    for h0 in ROUTES:pref[pk(h0)]=pref.get(pk(h0),0)+1
    i_r=0
    while i_r<len(ROUTES):
        h=ROUTES[i_r];i_r+=1
        go(pg,'#home',300);go(pg,h,1800);closeall(pg)
        test_fields(pg,None,h)
        if AUTO and len(ROUTES)<int(os.environ.get('MAXR','70')):
            for l in pg.evaluate("()=>[...document.querySelectorAll('#app a[href^=\"#\"]')].map(a=>a.getAttribute('href')).filter(x=>x&&x.length>2)"):
                k=pk(l)
                if l in seenR or pref.get(k,0)>=2:continue
                seenR.add(l);pref[k]=pref.get(k,0)+1;ROUTES.append(l)
        ops=pg.evaluate(OPENERS,None)[:LIMIT]
        for o in ops:
            go(pg,'#home',200);go(pg,h,1100);closeall(pg)
            pg.evaluate(OPENERS,None)
            try:pg.evaluate("n=>{const e=document.querySelector('[data-kbo=\"'+n+'\"]');if(e)e.click()}",o['n'])
            except Exception:continue
            pg.wait_for_timeout(900)
            op=anyopen(pg)
            if not op:
                # a page change, or something opened in the page itself (a tab, an expanded row): its fields too
                test_fields(pg,None,(h if pg.evaluate("location.hash")==h else pg.evaluate("location.hash"))+'>'+o['k'][:20])
                continue
            sc='#intm:not([hidden])' if 'intm' in op else '#ckask:not([hidden])' if 'ckask' in op else '#l2m:not([hidden])' if 'l2m' in op else '.dsbg'
            where=h+'>'+o['k'][:24]
            test_fields(pg,sc,where)
            # one level inside the pop-up: buttons that reveal more fields ("Add a title or note", tabs, steps)
            inner=pg.evaluate(OPENERS,sc)[:25]
            for b in inner:
                if not pg.evaluate("s=>!!document.querySelector(s)",sc):break
                if any(w in (b['k']+b['t']).lower() for w in ('close','cancel','post','send','save','confirm','delete','remove','go live','publish','list it','done')):continue
                try:pg.evaluate("([s,n])=>{const R=document.querySelector(s);const e=R&&R.querySelector('[data-kbo=\"'+n+'\"]');if(e)e.click()}",[sc,b['n']])
                except Exception:continue
                pg.wait_for_timeout(450)
                if pg.evaluate("s=>!!document.querySelector(s)",sc):test_fields(pg,sc,where+'>'+b['k'][:16])
                else:break
            closeall(pg)
        P('-- route',h,'fields so far',N,'fails',len(F),'t',int(time.time()-t0))
    e=[x for x in errs if 'ERR_FAILED' not in x and 'agent' not in x]
    P('errs',e[:5]);ctx.close();br.close()
P('FIELDS',N);P('FAILS',len(F),[ (a,b) for a,b,_ in F][:40])
