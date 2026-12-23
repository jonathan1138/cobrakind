# Mock (JD, Dec 23 14:29): collection card buttons with Performance as a button, and holdings row swipe ideas. Injected into the real page.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image, ImageDraw, ImageFont
import sys
OUT='tools/mock/dec23/collcard/'
CH='<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 17l5-5 4 3 8-8"/><path d="M15 7h5v5"/></svg>'
JS_CARD=r"""(v)=>{const CH=%r;const a=document.querySelector('.pfacts'),pl=document.querySelector('.pfpl');
const more=a.querySelector('details.pfmore'),sell=a.querySelector('.pflb'),add=a.querySelector('.pfadd');
const I='!important;';const pill=(t,st)=>{const b=document.createElement('button');b.type='button';b.innerHTML=t;b.setAttribute('style','display:inline-flex'+I+'align-items:center'+I+'justify-content:center'+I+'gap:7px'+I+'height:44px'+I+'border-radius:22px'+I+'font:600 14px Inter,sans-serif'+I+'padding:0 14px'+I+'white-space:nowrap'+I+(st||''));return b};
const ghost='background:rgba(255,255,255,.10)'+I+'color:#E8EDF7'+I+'border:0'+I;
const line='background:transparent'+I+'color:#E8EDF7'+I+'border:1px solid rgba(255,255,255,.28)'+I;
if(pl)pl.remove();
const ss=(x)=>sell.setAttribute('style',x);
if(v==='A'){a.style.setProperty('gap','7px','important');const p=pill(CH+'Performance',ghost+'flex:1 1 0'+I+'min-width:0'+I+'padding:0 8px'+I+'gap:5px'+I+'font-size:13px'+I);ss('flex:1 1 0'+I+'min-width:0'+I+'padding:0 8px'+I+'font-size:13px'+I);a.insertBefore(p,sell);add.setAttribute('style','padding:0 12px 0 4px'+I+'font-size:13px'+I)}
if(v==='B'){const p=pill(CH,ghost+'width:44px'+I+'padding:0'+I+'flex:none'+I);p.title='Performance';a.insertBefore(p,sell);ss('flex:1 1 auto'+I+'min-width:0'+I)}
if(v==='C'){a.setAttribute('style','flex-wrap:wrap'+I+'row-gap:10px'+I);const p=pill(CH+'Performance<span style="opacity:.6;margin-left:2px">›</span>',line+'flex:1 1 auto'+I);a.insertBefore(p,sell);sell.style.setProperty('order','5','important');add.style.setProperty('order','6','important');ss('flex:1 1 calc(100%% - 120px)'+I+'min-width:0'+I+'order:5'+I)}
if(v==='D'){const w=document.createElement('div');w.setAttribute('style','display:flex'+I+'flex:1 1 auto'+I+'height:44px'+I+'border-radius:22px'+I+'overflow:hidden'+I+'gap:2px'+I);
 const p=pill(CH+'Performance',ghost+'flex:1 1 0'+I+'border-radius:0'+I+'background:rgba(255,255,255,.12)'+I);a.insertBefore(w,sell);w.appendChild(sell);w.appendChild(p);ss('flex:1 1 0'+I+'border-radius:0'+I+'min-width:0'+I+'margin:0'+I+'padding:0 8px'+I+'height:44px'+I+'min-height:44px'+I+'align-self:stretch'+I+'display:flex'+I+'align-items:center'+I+'justify-content:center'+I)}
if(v==='E'){const vl=document.querySelector('.pfvl');const p=pill(CH+'Performance ›','background:rgba(255,255,255,.10)'+I+'color:#E8EDF7'+I+'border:0'+I+'height:34px'+I+'border-radius:17px'+I+'font-size:13px'+I+'margin-top:10px'+I+'padding:0 14px 0 11px'+I);vl.appendChild(p);ss('flex:0 0 auto'+I+'min-width:0'+I+'padding:0 26px'+I+'margin-left:auto'+I)}
}"""%CH
ROWS_CSS=r"""html body .pfw .pfr .pfra{visibility:visible!important}"""
JS_SW=r"""(v)=>{const R=[...document.querySelectorAll('.pfr')];const r=R[0],f=r.querySelector('.pfrf'),A=r.querySelector('.pfra');const I='!important;';
const st=document.createElement('style');st.textContent='html body .pfw .pfr .pfra{visibility:visible!important}';document.head.appendChild(st);
const bt=k=>A.querySelector('.pfx.'+k);
const mv=x=>{f.style.transition='none';f.style.transform='translate3d('+x+'px,0,0)'};
if(v==='S1a'){bt('ph').remove();bt('pd').remove();['sl','rm'].forEach(k=>bt(k).style.setProperty('width','76px','important'));mv(-152)}
if(v==='S1b'){mv(-256)}
if(v==='S2'){A.setAttribute('style','display:grid'+I+'grid-template-columns:80px 80px'+I+'grid-template-rows:1fr 1fr'+I+'gap:2px'+I+'background:#0b1220'+I);[...A.children].forEach(b=>b.style.setProperty('width','80px','important'));mv(-162)}
if(v==='S3l'){bt('sl').remove();bt('pd').remove();['ph','rm'].forEach(k=>bt(k).style.setProperty('width','76px','important'));mv(-152)}
if(v==='S3r'){A.setAttribute('style','left:0'+I+'right:auto'+I);bt('ph').remove();bt('rm').remove();['sl','pd'].forEach(k=>bt(k).style.setProperty('width','76px','important'));A.insertBefore(bt('sl'),A.firstChild);mv(152)}
if(v==='H1'){A.innerHTML='';A.setAttribute('style','width:40px'+I+'background:linear-gradient(90deg,#3a4a6a,'+getComputedStyle(document.documentElement).getPropertyValue('--msell')+')'+I);mv(-34)}
if(v==='H2'){R.slice(0,3).forEach(r=>{const g=document.createElement('i');g.setAttribute('style','position:absolute'+I+'right:3px'+I+'top:50%'+I+'transform:translateY(-50%)'+I+'width:4px'+I+'height:34px'+I+'border-radius:2px'+I+'background:rgba(255,255,255,.22)'+I+'z-index:3'+I+'pointer-events:none'+I);r.querySelector('.pfrf').appendChild(g)})}
if(v==='H3'){const h=document.querySelector('.pfw .pfscroll .pfr');const t=document.createElement('p');t.innerHTML='<span style="font-size:15px">←</span> Swipe an item for Sell, Photo, Price and Remove <b style="margin-left:auto;opacity:.6;font-weight:600">✕</b>';t.setAttribute('style','display:flex'+I+'gap:8px'+I+'align-items:center'+I+'margin:0 0 8px'+I+'padding:9px 12px'+I+'border-radius:10px'+I+'background:rgba(103,232,249,.10)'+I+'color:#BFEFF7'+I+'font:500 13px Inter,sans-serif'+I);h.parentNode.insertBefore(t,h)}
}"""
def shot(pg,el,path,pad=0,h=None):
    r=pg.evaluate("s=>{const r=document.querySelector(s).getBoundingClientRect();return [r.left,r.top,r.width,r.height]}",el)
    pg.screenshot(path=path,clip={'x':0,'y':max(0,r[1]-pad),'width':pg.viewport_size['width'],'height':h or r[3]+2*pad})
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def fresh():
        ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#coll-mystuff');pg.wait_for_timeout(3000);return ctx,pg
    for v in ['now','A','B','C','D','E']:
        ctx,pg=fresh()
        if v!='now':pg.evaluate(JS_CARD,v);pg.wait_for_timeout(200)
        shot(pg,'.pfb',OUT+'card-'+v+'.png',6);ctx.close()
    for v in ['S1a','S1b','S2','S3l','S3r','H1','H2','H3']:
        ctx,pg=fresh()
        pg.evaluate("()=>{const r=document.querySelector('.pfr');window.scrollTo(0,0);document.querySelector('.pfw .pfscroll').scrollTop=0}")
        pg.evaluate(JS_SW,v);pg.wait_for_timeout(250)
        r=pg.evaluate("()=>{const r=document.querySelector('.pfr').getBoundingClientRect();return r.top}")
        pg.screenshot(path=OUT+'sw-'+v+'.png',clip={'x':0,'y':r-(70 if v=='H3' else 10),'width':pg.viewport_size['width'],'height':(330 if v=='H2' else 140)+(60 if v=='H3' else 0)});ctx.close()
    ctx,pg=fresh()
    pg.evaluate("()=>{ckAsk({title:'Remove Terminator 2: Judgment Day?',body:'It comes off All my stuff and your profile. Your price history for it is kept.',ok:'Remove',no:'Keep it',danger:true})}");pg.wait_for_timeout(700)
    pg.screenshot(path=OUT+'confirm.png');ctx.close()
