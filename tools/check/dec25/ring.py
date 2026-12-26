# Dec 25 23:39: the highlight sits exactly on the box you see (search boxes with an icon too); Done sits 10px above the keyboard at the right, at the sizes measured on JD's phone
import json
src=open('/home/claude/cobrakind/tools/check/dec25/fields.py').read();exec(src[:src.index('F=0')]);exec(src[src.index('colls=[{'):].split('\n')[0]);exec(src[src.index('W0='):src.index('Q="""')]);F=0
def ok(n,v,x=''):
    global F
    if not v:F+=1;print('FAIL',n,x)
R="""()=>{const t=document.activeElement,S=t.closest('.sheet,.dsheet,.ckaskb'),L=[...S.querySelectorAll('.ffr')];if(L.length!==1)return ['rings',L.length];const e=L[0],c=getComputedStyle(e),q=getComputedStyle(t);
// the visible box: nothing else around the field shows an edge of its own
let x=e.parentElement,o=null;for(let k=0;k<2&&x&&x!==S;k++,x=x.parentElement){const d=getComputedStyle(x);if(x.offsetHeight<90&&parseFloat(d.borderTopWidth)>0&&parseFloat(d.borderTopLeftRadius)>=4)o=x.className}
return [e.contains(t),c.outlineStyle+c.outlineWidth,parseFloat(c.borderTopLeftRadius)>=4,e===t||(q.outlineStyle==='none'&&q.boxShadow==='none'),o,e.className]}"""
def rg(pg,n):
    r=pg.evaluate(R);ok(n,r[0] is True and r[1]=='solid2px' and r[2] and r[3] and not r[4],r)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,ph,"Object.defineProperty(screen,'height',{get:()=>912});localStorage.setItem('ck-colls',%s)"%json.dumps(json.dumps(colls)));pg.goto(BASE+'#basket-at');pg.wait_for_timeout(5000)
        pg.evaluate("()=>{const e=[...document.querySelectorAll('button')].find(e=>e.offsetWidth&&!e.closest('[inert]')&&/^\\W*Add$/.test(e.textContent.trim()));e&&e.click()}");pg.wait_for_timeout(2500)
        i=pg.locator('#intm input[type=search],#intm .favsrch input,#fdq').first
        if i.count():i.focus();i.press_sequentially('Cl');pg.wait_for_timeout(1500);rg(pg,(ph,'add search'));pg.screenshot(path=f'/tmp/rg_{int(ph)}_add.png')
        else:ok((ph,'add search'),0,'missing')
        for n,js,L in D:
            pg.evaluate("()=>{for(const i of['intm','ckask'])document.getElementById(i).hidden=true;"+js+"}");pg.wait_for_timeout(800)
            for s in L:
                pg.locator(s).first.focus();pg.wait_for_timeout(120)
                if s not in('#ctp','#trca','#pdin'):rg(pg,(ph,n,s))
        if ph:
            for ih,bar in((790,0),(844,58)):
                pg.set_viewport_size({'width':420,'height':ih})
                for js,s,kb in((D[0][1],'#ctm',347),(D[0][1],'#ctp',321)):
                    pg.evaluate("()=>{document.getElementById('intm').hidden=true;"+js+"}");pg.wait_for_timeout(700);pg.locator(s).focus();pg.wait_for_timeout(900)
                    r=pg.evaluate("(r=>[innerHeight-r.bottom,innerWidth-r.right])(document.getElementById('kbdone').getBoundingClientRect())");ok(('done',ih,s),abs(r[0]-(kb+bar)-10)<=3 and r[1]==12,r)
                    pg.evaluate("h=>{let d=document.getElementById('kbx')||document.body.appendChild(Object.assign(document.createElement('div'),{id:'kbx'}));d.style.cssText=`position:fixed;left:0;right:0;bottom:0;height:${h}px;background:#888;z-index:99999999`}",kb+bar);pg.screenshot(path=f'/tmp/rg_kb_{ih}_{s[1:]}.png')
                    pg.evaluate("document.getElementById('kbx').remove()")
        ctx.close()
print('FAILS',F)
