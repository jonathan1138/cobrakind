# JD Dec 14 batch: baskets order, Board, public basket cards, listing photo fit, market hero post buttons, lots
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
R=['g:snes:1887','g:snes:1671']
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1} for r in R]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
SHOT='--shots' in sys.argv;ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
def rect(pg,s):return pg.evaluate("(s=>{const e=document.querySelector(s);if(!e)return null;const b=e.getBoundingClientRect();return {t:b.top+scrollY,b:b.bottom+scrollY,l:b.left,r:b.right,w:b.width,h:b.height}})",s)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for LT in [False,True]:
        tag='l' if LT else 'k'
        ctx,pg,errs=page(b,False,LT,INIT);pg.set_viewport_size({'width':1440,'height':1000})
        pg.goto(BASE+'#baskets');pg.wait_for_timeout(3000)
        xs=[rect(pg,s)['l'] for s in ['.bkc3','.bkc1','.bkc2']];chk(xs[0]<xs[1]<xs[2],'Want | Collections | Selling %s'%xs)
        st=pg.evaluate("[...document.querySelectorAll('.bkstat small')].map(x=>x.textContent).join('|')");chk(st=='Want lists|Collection|Selling','header tiles '+st)
        chk(pg.evaluate("getComputedStyle(document.querySelector('.bkc2 .bkemp2')).borderTopWidth")=='0px','no top line')
        if SHOT:pg.screenshot(path='/tmp/ks/b14_baskets_%s.png'%tag)
        pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(2500)
        chk(pg.locator('.pfbd').evaluate('e=>e.textContent.trim()')=='Board','Board on desktop')
        # public want basket
        pg.goto(BASE+'#basket-l3');pg.wait_for_timeout(3000)
        txt=pg.locator('#app').inner_text();chk('I have these items' in txt and 'fill it' not in txt,'I have these items')
        chk(pg.locator('.bxtile').count()==0,'no item cards with buttons (Dec 15: split list + preview instead)')
        pg.goto(BASE+'#basket-l4');pg.wait_for_timeout(3000)
        chk(pg.locator('.bxtile').count()==0,'no item cards (sale lot)')
        c=rect(pg,'.ppwho');bb=rect(pg,'.ppwhob');av=rect(pg,'.ppwho .av')
        chk(bb['r']<=c['r']-8 and abs((bb['t']+bb['h']/2)-(av['t']+av['h']/2))<6,'poster buttons inside and centred %s %s'%(round(bb['r']),round(c['r'])))
        if SHOT:pg.evaluate("document.querySelector('.ppwho').scrollIntoView({block:'center'})");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ks/b14_poster_%s.png'%tag)
        # listing photo
        for w in [1440,1206,960]:
            pg.set_viewport_size({'width':w,'height':1000})
            pg.goto(BASE+'#g-snes-1674');pg.wait_for_timeout(3000);pg.locator('[data-dpk^="r"]').first.click();pg.wait_for_timeout(2500)
            h1=rect(pg,'.ppL h1');f=rect(pg,'.ppfacts');R0=rect(pg,'.ppR');cv=rect(pg,'.ppslide .cv')
            chk(abs(R0['t']-h1['t'])<2 and abs(R0['b']-f['b'])<2,'photo %d: top %d/%d bottom %d/%d'%(w,R0['t'],h1['t'],R0['b'],f['b']))
            chk(cv['t']>=R0['t']-1 and cv['b']<=R0['b']+1 and cv['l']>=R0['l']-1 and cv['r']<=R0['r']+1,'picture fits inside %d'%w)
            sc=rect(pg,'.ppwho');sb=rect(pg,'.ppwhob');chk(sb['r']<=sc['r']-8,'sold-by buttons inside %d'%w)
            if SHOT:pg.screenshot(path='/tmp/ks/b14_pp%d_%s.png'%(w,tag))
        # market hero
        pg.set_viewport_size({'width':1440,'height':1000})
        for w in [1440,1100,900]:
            pg.set_viewport_size({'width':w,'height':1000});pg.goto(BASE+'#games');pg.wait_for_timeout(3500)
            j=rect(pg,'[data-mjoin]');p1=rect(pg,'.mjpost.a');p2=rect(pg,'.mjpost.b');hl=rect(pg,'.mhl')
            chk(p1 and p2 and p2['r']<=j['l'] and p1['r']<=p2['l'] and abs(p2['t']-j['t'])<2 and j['r']<=hl['r']+1,'hero buttons left of Join %d'%w)
            if SHOT and w==1440:pg.screenshot(path='/tmp/ks/b14_hero_%s.png'%tag)
        pg.set_viewport_size({'width':1440,'height':1000});pg.goto(BASE+'#games');pg.wait_for_timeout(3500)
        pg.locator('[data-mpt="lots"]').click();pg.wait_for_timeout(3000)
        chk(not pg.locator('.hotb>.bdock').first.is_visible(),'no footer on Lots')
        if pg.locator('.mp-lots .lotra').count():
            a=rect(pg,'.mp-lots .lotra');chk(a['w']>=139,'bigger lot pictures %d'%a['w'])
        if SHOT:pg.evaluate("document.querySelector('.mppanel').scrollIntoView()");pg.wait_for_timeout(400);pg.screenshot(path='/tmp/ks/b14_lots_%s.png'%tag)
        pg.locator('[data-mpt="rv"]').click();pg.wait_for_timeout(2500)
        chk(not pg.locator('.hotb>.bdock').first.is_visible(),'no footer on Reviews')
        pg.locator('[data-mpt="act"]').click();pg.wait_for_timeout(2500)
        chk(pg.locator('.hotb>.bdock').first.is_visible(),'footer stays on Activity')
        # hero button works
        pg.locator('.mjpost.a').click();pg.wait_for_timeout(1500)
        chk(pg.evaluate("!!document.querySelector('#intm:not([hidden]) .sheet, .sheet')"),'Post a want opens its sheet')
        print('  errs',errs);ctx.close()
    # phone
    ctx,pg,errs=page(b,True,False,INIT);pg.goto(BASE+'#games');pg.wait_for_timeout(3500)
    j=rect(pg,'[data-mjoin]');p2=rect(pg,'.mjpost.b');W=pg.evaluate('innerWidth')
    chk(j['r']<=W-15 and p2['r']<=W-15,'phone hero fits (one full-width row since Dec 15)')
    if SHOT:pg.screenshot(path='/tmp/ks/b14_hero_ph.png')
    pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(2500);chk(pg.locator('.pfbd').evaluate('e=>e.textContent.trim()')=='Board','Board on phone')
    print('  errs',errs);ctx.close();b.close()
print('ALL PASS' if ok else 'SOME FAIL')
