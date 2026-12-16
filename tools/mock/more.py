# Renders the four extra mocks (JD, Dec 15) on real pages, phone light and dark, and pairs each as one image.
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from PIL import Image
from playwright.sync_api import sync_playwright
M='/home/claude/cobrakind/tools/mock/'
JS=open(M+'more.js').read();CSS=open(M+'l2depth.css').read()+open(M+'more.css').read()
now=int(time.time()*1000)
watch=[{'ref':r,'c':1,'e':0,'at':now-k*1000,'t':''} for k,r in enumerate(['g:snes:1887','g:nes:334','g:snes:1671','g:snes:340','pm:1062','pm:829'])]
INIT="try{localStorage.setItem('ck-watch',%s)}catch(e){}"%json.dumps(json.dumps(watch))
def inject(pg):pg.add_style_tag(content=CSS);pg.add_script_tag(content=JS)
shots={}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [False,True]:
        ctx,pg,errs=page(b,True,light,INIT);gfonts.use(pg);t='light' if light else 'dark'
        # 1 reviews
        pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3000)
        pg.evaluate("(()=>{const b=[...document.querySelectorAll('button,a')].find(e=>/^Reviews/.test(e.textContent.trim()));if(b)b.click()})()");pg.wait_for_timeout(1800)
        inject(pg);print('rv',pg.evaluate("ckMockReviews()"));pg.wait_for_timeout(2200)
        pg.evaluate("document.querySelector('.rvb').scrollIntoView({block:'start'});scrollBy(0,-62)");pg.wait_for_timeout(700);pg.screenshot(path=f'/tmp/ks/mk_rev_{t}.png')
        # 2 watchlist
        pg.goto(BASE+'#watchlist');pg.wait_for_timeout(3000);inject(pg);print('wl',pg.evaluate("ckMockWatch()"));pg.wait_for_timeout(600)
        pg.evaluate("scrollTo(0,document.documentElement.scrollHeight)");pg.wait_for_timeout(1300);pg.screenshot(path=f'/tmp/ks/mk_wl_{t}.png')
        # 4 listing (a seller's listing from the Zelda board)
        pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3000);pg.evaluate("(()=>{const b=[...document.querySelectorAll('button,a')].find(e=>/^This market/.test(e.textContent.trim()));if(b)b.click()})()");pg.wait_for_timeout(1500);pg.evaluate("document.querySelector('.lvl>.r').scrollIntoView({block:'center'})");pg.wait_for_timeout(500);pg.evaluate("(()=>{const el=document.querySelector('.lvl>.r');el.onclick({target:el})})()");pg.wait_for_timeout(2500)
        pg.evaluate("window.__ngart=(document.querySelector('.ppcar img')||{}).outerHTML||''")
        inject(pg);print('lp',pg.url,pg.evaluate("ckMockListing(214,10,1)"));pg.wait_for_timeout(500)
        pg.evaluate("(document.querySelector('.lpx')||document.body).scrollIntoView({block:'center'})");pg.wait_for_timeout(600);pg.screenshot(path=f'/tmp/ks/mk_lp_{t}.png')
        # 3 deal in messages
        pg.goto(BASE+'#messages');pg.wait_for_timeout(2500);inject(pg)
        print('ng',pg.evaluate("ckMockDeal()"));pg.wait_for_timeout(1800)
        pg.evaluate("document.querySelector('.ngb2').scrollIntoView({block:'start'});scrollBy(0,-80)");pg.wait_for_timeout(500);pg.screenshot(path=f'/tmp/ks/mk_ng_{t}.png')
        print(t,[e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    b.close()
for k in ['rev','wl','lp','ng']:
    a=Image.open(f'/tmp/ks/mk_{k}_dark.png');c=Image.open(f'/tmp/ks/mk_{k}_light.png')
    W=Image.new('RGB',(a.width+c.width+24,max(a.height,c.height)),(128,128,128));W.paste(c,(0,0));W.paste(a,(c.width+24,0))
    W=W.resize((W.width//2,W.height//2));W.save(f'/tmp/ks/mock_{k}.png')
