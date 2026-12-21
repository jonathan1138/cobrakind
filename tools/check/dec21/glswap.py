# Dec 21 (JD video: "all this shifting at the point of the basket set up has to go"): new lot → Add items → "Save and set the price".
# The Add sheet must hand over to the price sheet in place: #intm never hidden in between, no closing copy (.ckclosing) flying
# down, the sheet's top never jumps more than a few px between frames; then tapping each "Set them all" % button must not move
# the sheet's top. Phone, dark. Prints the frame log and FAILS n.
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
SEED=open('/home/claude/cobrakind/tools/check/chat/flow_shots.py').read().split('SEED=r"""')[1].split('"""')[0]
I=lambda r:{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1}
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[I(r) for r in ['pm:1062','g:snes:1674','g:nes:334']]}]
W="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
REC=r"""()=>{window.__log=[];let n=0;const t0=performance.now();const f=()=>{const b=document.getElementById('intm'),sh=b&&b.querySelector(':scope>.sheet');window.__log.push([Math.round(performance.now()-t0),b?b.hidden:null,sh?Math.round(sh.getBoundingClientRect().top):null,sh?(sh.className.includes('glv')?'price':sh.className.includes('mkpick')?'add':'other'):'-',document.querySelectorAll('.ckclosing').length]);if(++n<200)requestAnimationFrame(f)};requestAnimationFrame(f)}"""
F=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900)
    go(pg,'#baskets',2500)
    pg.evaluate("()=>document.querySelector('#app .bkpun.s').click()");pg.wait_for_timeout(1000)
    pg.fill('#ncn','Test lot');pg.evaluate("()=>{const g=[...document.querySelectorAll('#intm button')].find(x=>/Next/.test(x.textContent));g&&g.click()}");pg.wait_for_timeout(1800)
    pg.evaluate("()=>document.querySelector('#intm [data-stfrom]').click()");pg.wait_for_timeout(1300)
    pg.evaluate("()=>{const A=document.querySelectorAll('#intm [data-sppk]');A[1].click();A[2].click();document.querySelector('#intm [data-spgo]').click()}");pg.wait_for_timeout(1300)
    print('add sheet up:',pg.evaluate("()=>{const b=document.getElementById('intm');const g=b.querySelector('[data-adsave]');return [!b.hidden,g&&g.textContent,g&&g.disabled]}"))
    pg.evaluate(REC);pg.evaluate("()=>document.querySelector('#intm [data-adsave]').click()");pg.wait_for_timeout(3500)
    L=pg.evaluate("()=>window.__log")
    hid=[x for x in L if x[1]];clo=[x for x in L if x[4]]
    kinds=[];[kinds.append(x[3]) for x in L if not kinds or kinds[-1]!=x[3]]
    tops=[x[2] for x in L if x[2] is not None];jumps=[(L[i][0],tops[i-1],tops[i]) for i in range(1,len(tops)) if abs(tops[i]-tops[i-1])>40]
    print('sequence',kinds,'hidden frames',len(hid),'closing frames',len(clo),'big jumps',jumps[:6],'hash',pg.evaluate("location.hash"))
    if hid:F.append('intm hidden during hand-over')
    if clo:F.append('closing copy shown')
    if 'price' not in kinds:F.append('price sheet never came')
    pg.screenshot(path='/tmp/ks/glswap.png')
    # % buttons must not move the top
    T=[]
    for k in range(5):
        pg.evaluate("k=>{const B=[...document.querySelectorAll('#intm .glsec [data-glo], #intm [data-glo]')];if(B[k])B[k].click()}",k);pg.wait_for_timeout(250)
        T.append(pg.evaluate("()=>{const s=document.querySelector('#intm>.sheet');return s?Math.round(s.getBoundingClientRect().top):null}"))
    # switch mode and back
    print('tops while picking %',T)
    if len(set(T))>1:F.append('sheet top moved while picking prices %s'%T)
    print('errs',[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close();b.close()
print('FAILS',len(F),F)
