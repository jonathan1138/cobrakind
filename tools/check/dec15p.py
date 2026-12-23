# JD Dec 15: What I paid first in ⋯, a price control with the number pad, Please set on every card with the last market price as a guide;
# the details card is bigger, shows every photo, tap to zoom (pinch/drag), add photos from it.
import sys,re,json,io,base64;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
def ph(c1,c2,txt):
    im=Image.new('RGB',(640,480),c1);d=ImageDraw.Draw(im)
    for k in range(0,640,40):d.line([(k,0),(k+200,480)],fill=c2,width=14)
    d.rectangle([220,180,420,300],fill=(250,250,250));d.text((250,230),txt,fill=(0,0,0))
    b=io.BytesIO();im.save(b,'JPEG',quality=70);return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
P=[ph((30,60,110),(200,80,60),'Front'),ph((40,110,70),(230,200,60),'Back'),ph((90,40,100),(80,200,220),'Inside')]
def I(r,**k):
    d={'ref':r,'cond':'Excellent','note':'','photos':[],'added':1};d.update(k);return d
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[I('pm:1062',photos=P),I('pm:829',paid=1500),I('g:snes:1674'),I('g:nes:334')]}]
INIT="try{localStorage.setItem('ck-colls',%s);localStorage.setItem('ck-pfview',sessionStorage.getItem('d15pv')||'preview')}catch(e){}"%json.dumps(json.dumps(colls))
SH='--shots' in sys.argv
ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [False,True]:
        ctx,pg,errs=page(b,True,light,INIT);gfonts.use(pg);tag='l' if light else 'd'
        pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3000)
        pg.evaluate("scrollTo(0,document.documentElement.scrollHeight)");pg.wait_for_timeout(1200)
        C=pg.evaluate("[...document.querySelectorAll('.pfsplit .bxpv .pfpdb')].map(b=>b.className.split(' ').pop()+':'+b.innerText.replace(/\\n/g,' '))")
        chk(len(C)==4 and sum(c.startswith('need') for c in C)==3 and any(c.startswith('set') and '$1,500' in c for c in C) and all(('Last sold' in c or 'Ref price' in c or 'Fair value' in c) for c in C if c.startswith('need')),f'{tag}: every preview card asks for what you paid, with a guide price {C}')
        if SH:pg.screenshot(path=f'/tmp/ks/d15p_card_{tag}.png')
        RB=pg.evaluate("[...document.querySelectorAll('.pfsplit .bxli')].map(b=>(b.querySelector('b').textContent)+':'+!!b.querySelector('.bxpdr'))")
        chk(sorted(RB)==sorted(['Gorgar:true','Fathom:false','Contra:true','Super Mario World:true']),f'{tag}: red Set what you paid reminder on the left for unpriced items only {RB}')
        cl=pg.evaluate("getComputedStyle(document.querySelector('.pfsplit .bxpdr')).color");print('   reminder colour',cl)
        # ⋯ menu: What I paid first
        pg.evaluate("document.querySelector('.pfsplit .bxpv.cur .pfm>summary').click()");pg.wait_for_timeout(500)
        M=pg.evaluate("[...document.querySelectorAll('#intm .pfmsb button,#intm .pfmsb a')].map(b=>b.textContent.trim())")
        chk(M and M[0].startswith('What I paid'),f'{tag}: What I paid leads the ⋯ menu {M[:3]}')
        if SH:pg.screenshot(path=f'/tmp/ks/d15p_menu_{tag}.png')
        pg.evaluate("document.querySelector('#intm .pfmsb [data-pfpaid]').click()");pg.wait_for_timeout(600)
        S=pg.evaluate("(()=>{const i=document.getElementById('pdin');return i&&[document.activeElement===i,i.inputMode,i.placeholder,!!document.querySelector('.pdsheet .pstep'),(document.querySelector('.pdsheet .pdref')||{}).innerText,document.getElementById('pdgo').disabled]})()")
        chk(S and S[0] and S[1]=='decimal' and S[3] and S[5] and 'Last market price' in (S[4] or '')+'' or (S and re.search('Ref price|Fair value',S[4] or '')),f'{tag}: the price control opens focused on the number pad, guide price shown, Save waits for a price {S}')
        if SH:pg.screenshot(path=f'/tmp/ks/d15p_sheet_{tag}.png')
        pg.click('.pdsheet [data-pduse]');pg.wait_for_timeout(200);v0=pg.input_value('#pdin')
        pg.click('.pdsheet [data-pdst="1"]');pg.wait_for_timeout(200);v1=pg.input_value('#pdin')
        chk(v0 and int(v1)>int(v0),f'{tag}: Use it fills the guide price, + raises it ({v0} → {v1})')
        pg.fill('#pdin','2400');pg.wait_for_timeout(200);h=pg.inner_text('#pdhint')
        chk('+$8' in h and '%' in h,f'{tag}: live gain against fair value: {h}')
        if SH:pg.screenshot(path=f'/tmp/ks/d15p_sheet2_{tag}.png')
        pg.click('#pdgo');pg.wait_for_timeout(1500)
        C2=pg.evaluate("[...document.querySelectorAll('.pfsplit .bxpv .pfpdb.set')].map(b=>b.innerText.replace(/\\n/g,' '))")
        chk(any('$2,400' in c for c in C2),f'{tag}: saved, the card shows it {C2}')
        chk(pg.evaluate("[...document.querySelectorAll('.pfsplit .bxli')].filter(b=>/Gorgar/.test(b.textContent)).every(b=>!b.querySelector('.bxpdr'))"),f'{tag}: the reminder goes once it is set')
        if SH:pg.screenshot(path=f'/tmp/ks/d15p_rem_{tag}.png')
        # details card: big gallery with every photo
        pg.evaluate("document.querySelectorAll('.pfsplit .bxli').forEach((b,i)=>{if(/Gorgar/.test(b.textContent))b.click()})");pg.wait_for_timeout(1200)
        pg.evaluate("[...document.querySelectorAll('.pfsplit .bxpv')].find(p=>/Gorgar/.test(p.innerText)).querySelector('.bxpvgo').click()");pg.wait_for_timeout(900)
        G=pg.evaluate("(()=>{const g=document.querySelector('.dtsheet .dtg');if(!g)return null;const r=g.querySelector('.dtgs').getBoundingClientRect();return [g.querySelectorAll('.dtgs img').length,g.querySelectorAll('.dtgs.art').length,Math.round(r.width),Math.round(r.height),(g.querySelector('.dtgz')||{}).textContent,(g.querySelector('.dtgadd')||{}).textContent,[...document.querySelectorAll('.dtsheet .dtfacts dt')].map(d=>d.textContent)]})()")
        chk(G and G[0]>=3 and G[1]==1 and G[4]=='1 / 4' and G[3]>=280 and 'Add photos' in G[5] and G[6][0]=='What I paid',f'{tag}: details card shows all 3 photos plus the drawing, large, with Add photos and What I paid {G}')
        if SH:pg.screenshot(path=f'/tmp/ks/d15p_det_{tag}.png')
        pg.evaluate("const t=document.querySelector('.dtgt');t.scrollLeft=t.clientWidth");pg.wait_for_timeout(500)
        chk(pg.evaluate("document.querySelector('.dtgz b').textContent")=='2 / 4',f'{tag}: swiping the gallery counts photos')
        pg.click('.dtgs[data-zoom="1"]');pg.wait_for_timeout(700)
        Z=pg.evaluate("(()=>{const z=document.getElementById('ckzoom');return z&&[z.querySelectorAll('.zs').length,z.querySelector('.zn').textContent,Math.round(z.getBoundingClientRect().height),innerHeight]})()")
        chk(Z and Z[0]==4 and Z[1]=='2 / 4' and Z[2]==Z[3],f'{tag}: tapping a photo opens it full screen on that photo {Z}')
        # tap to zoom
        bx=pg.evaluate("(()=>{const r=document.querySelectorAll('#ckzoom .zs')[1].getBoundingClientRect();return [r.left+r.width*.3,r.top+r.height*.4]})()")
        pg.touchscreen.tap(bx[0],bx[1]);pg.wait_for_timeout(500)
        T=pg.evaluate("[getComputedStyle(document.querySelectorAll('#ckzoom .zi')[1]).transform,document.getElementById('ckzoom').classList.contains('zd')]")
        chk(T[1] and 'matrix(2.5' in T[0],f'{tag}: a tap zooms in where you tapped {T}')
        if SH:pg.screenshot(path=f'/tmp/ks/d15p_zoom_{tag}.png')
        # pinch out further with two pointers
        cdp=ctx.new_cdp_session(pg);cx,cy=200,420
        cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':cx-30,'y':cy,'id':1},{'x':cx+30,'y':cy,'id':2}]})
        for i in range(1,9):cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':cx-30-i*8,'y':cy,'id':1},{'x':cx+30+i*8,'y':cy,'id':2}]});pg.wait_for_timeout(16)
        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(300)
        s2=pg.evaluate("new DOMMatrix(getComputedStyle(document.querySelectorAll('#ckzoom .zi')[1]).transform).a")
        chk(s2>2.6,f'{tag}: pinch zooms in more ({s2:.2f})')
        pg.touchscreen.tap(bx[0],bx[1]);pg.wait_for_timeout(500)
        s3=pg.evaluate("new DOMMatrix(getComputedStyle(document.querySelectorAll('#ckzoom .zi')[1]).transform).a")
        chk(abs(s3-1)<.01,f'{tag}: another tap zooms back out ({s3})')
        pg.keyboard.press('Escape');pg.wait_for_timeout(300)
        chk(pg.evaluate("!document.getElementById('ckzoom')&&!document.getElementById('intm').hidden"),f'{tag}: closing the viewer returns to the details card')
        # Please set from the details card of an unpriced item
        pg.evaluate("document.getElementById('intm').hidden=true")
        pg.evaluate("[...document.querySelectorAll('.pfsplit .bxli')].find(b=>/Contra/.test(b.textContent)).click()");pg.wait_for_timeout(1200)
        pg.evaluate("[...document.querySelectorAll('.pfsplit .bxpv')].find(p=>/Contra/.test(p.innerText)).querySelector('.bxpvgo').click()");pg.wait_for_timeout(900)
        if SH:pg.screenshot(path=f'/tmp/ks/d15p_det2_{tag}.png')
        pg.click('.dtsheet .dtpd.need');pg.wait_for_timeout(500);pg.fill('#pdin','150');pg.click('#pdgo');pg.wait_for_timeout(1800)
        R=pg.evaluate("(()=>{const s=document.querySelector('#intm .dtsheet');return s&&[document.getElementById('intm').hidden,s.querySelector('#dt-h').textContent,(s.querySelector('.dtpd')||{}).innerText]})()")
        chk(R and not R[0] and 'Contra' in R[1] and '$150' in R[2],f'{tag}: set from the details card, it comes back showing it {R}')
        pg.evaluate("document.getElementById('intm').hidden=true")
        # list view prompt
        pg.evaluate("sessionStorage.setItem('d15pv','list')");pg.reload();pg.wait_for_timeout(3000)
        L=pg.evaluate("[document.querySelectorAll('.pflist .pfpdq').length,document.querySelectorAll('.pflist .pfr').length]")
        chk(L[0]==3 and L[1]==4,f'{tag}: list rows show Paid? Set until it is set {L}')
        if SH:
            pg.evaluate("scrollTo(0,document.documentElement.scrollHeight)");pg.wait_for_timeout(1000);pg.screenshot(path=f'/tmp/ks/d15p_list_{tag}.png')
        pg.evaluate("sessionStorage.removeItem('d15pv')")
        print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    # desktop: details card wider, zoom arrows
    ctx,pg,errs=page(b,False,False,INIT);pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3000)
    pg.evaluate("[...document.querySelectorAll('[data-itd]')].find(a=>/Gorgar/.test(a.closest('.bxpv,.pfr').innerText)).click()");pg.wait_for_timeout(900)
    w=pg.evaluate("Math.round(document.querySelector('.dtsheet').getBoundingClientRect().width)");chk(w>=660,f'desktop: details card wider ({w})')
    pg.click('.dtgs[data-zoom="0"]');pg.wait_for_timeout(600);pg.click('#ckzoom .znav.n');pg.wait_for_timeout(900)
    chk(pg.evaluate("document.querySelector('#ckzoom .zn').textContent")=='2 / 4','desktop: arrows step through photos')
    if SH:pg.screenshot(path='/tmp/ks/d15p_desk.png')
    print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);b.close()
print('ALL PASS' if ok else 'SOME FAIL')
