# Dec 25 20:42: empty stars on the deal page show in both modes; the chat's Rate button is the green go button
import sys,json,time;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
now=int(time.time()*1000);tid=now+5
W={"n":"Dana Reyes","ini":"DR","ac":"#77726A","st":3}
TH=[{"id":tid,"with":W,"about":{"t":"Superman","label":"For sale","side":"offer","mode":"have","price":27,"href":"#g-n64-420","itemHref":"#g-n64-420"},"msgs":[{"from":"them","ts":now,"text":"Got it, thanks"}],"ts":now}]
DL=[{"id":now,"role":"buyer","with":W,"item":{"t":"Superman","href":"#g-n64-420","cond":"Complete in box"},"price":27,"step":3,"thread":tid,"ts":now,"meet":None,"rated":0,"stars":0}]
INIT="try{localStorage.setItem('ck-deals',%s);localStorage.setItem('ck-threads',%s)}catch(e){}"%(json.dumps(json.dumps(DL)),json.dumps(json.dumps(TH)))
F=0
SET="m=>{document.documentElement.dataset.theme=m;document.documentElement.style.colorScheme=m}"
def ok(n,v):
    global F
    if not v:F+=1;print('FAIL',n)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        for m in('light','dark'):
            ctx,pg,errs=page(br,ph,ph,INIT);pg.goto(BASE+'#deal-%d'%now);pg.wait_for_selector('.rstars',timeout=30000);pg.evaluate(SET,m);pg.wait_for_timeout(1200)
            g="""()=>{const w=getComputedStyle(document.documentElement).getPropertyValue('--x-want');const P=document.createElement('i');P.style.color='var(--x-want)';document.body.append(P);const W=getComputedStyle(P).color;P.remove();
              return [...document.querySelectorAll('.rstars button')].filter(e=>!e.closest('[inert]')).map(e=>{const c=getComputedStyle(e);return [c.color===W?'full':c.color,c.webkitTextStrokeColor===W,e.offsetWidth]})}"""
            a=pg.evaluate(g);ok((ph,m,'empty',a),len(a)==5 and all(x[0]=='rgba(0, 0, 0, 0)' and x[1] for x in a))
            e=pg.evaluate("""()=>{const P=document.createElement('i');P.style.color='var(--n-t3)';document.body.append(P);const T=getComputedStyle(P).color;P.remove();const x=[...document.querySelectorAll('.stars i')].find(x=>!x.closest('[inert]')&&x.offsetWidth);return !!x&&getComputedStyle(x).color===T}""");ok((ph,m,'member stars'),e)
            pg.locator('.rstars').scroll_into_view_if_needed();pg.screenshot(path=f'/tmp/ks/rate_{int(ph)}_{m}_0.png')
            pg.locator('.rstars button').nth(2).click();pg.wait_for_timeout(500);b=pg.evaluate(g)
            ok((ph,m,'picked',b),[x[0]=='full' for x in b]==[True]*3+[False]*2 and [x[2] for x in a]==[x[2] for x in b])
            pg.screenshot(path=f'/tmp/ks/rate_{int(ph)}_{m}_1.png')
            pg.goto(BASE+'#messages-%d'%tid);pg.wait_for_timeout(2500);pg.evaluate(SET,m);pg.wait_for_timeout(400)
            r=pg.evaluate("""()=>{const e=[...document.querySelectorAll('.flow .fb.ok')].find(x=>!x.closest('[inert]')&&x.offsetWidth);if(!e)return [location.hash,document.querySelectorAll('.flow').length];const P=document.createElement('i');P.style.color='var(--x-up)';document.body.append(P);const U=getComputedStyle(P).color;P.remove();return [e.tagName,e.textContent,getComputedStyle(e).backgroundColor===U,e.offsetHeight]}""")
            print(ph,m,r);ok((ph,m,'button',r),r[0]=='A' and r[2]);pg.screenshot(path=f'/tmp/ks/rate_{int(ph)}_{m}_2.png')
            ok((ph,m,errs),not [e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
print('FAILS',F)
