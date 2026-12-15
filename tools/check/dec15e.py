# JD Dec 15: basket cards cleaned up (one colour, kind chip, ⋯ menu, action by Add) and quiet cards with sayings
# for markets and basket performance with too little activity.   python3 tools/check/dec15e.py [--shots]
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
I=lambda r:{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1}
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[I('pm:1062'),I('pm:829')]},
 {'id':'pp','name':'Popeye Buys','desc':'','side':'have','vis':'private','created':2,'items':[I('pm:1062')]},
 {'id':'ww','name':'Rocky collection','desc':'','side':'want','vis':'private','created':3,'items':[I('pm:829')]},
 {'id':'em','name':'Empty one','desc':'','side':'have','vis':'private','created':4,'items':[]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
SH='--shots' in sys.argv
ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [False,True]:
        ctx,pg,errs=page(b,True,light,INIT);gfonts.use(pg);pg.goto(BASE);pg.wait_for_timeout(1200);tag='l' if light else 'd'
        bgs=[]
        for id,kind,cta in [('mystuff','Collection','Sell some'),('pp','Selling','Sell These'),('ww','Want list','Post Want Listings')]:
            go(pg,'basket-'+id,2800)
            R=pg.evaluate("(()=>{const b=document.querySelector('.pfw>.pfb');return {bg:getComputedStyle(b).backgroundColor,kind:(b.querySelector('.pfkind')||{}).textContent,stat:(b.querySelector('.pfstat')||{}).textContent,live:!!b.querySelector('.pflive'),acts:[...b.querySelectorAll('.pfacts>*')].map(e=>e.tagName==='DETAILS'?'more':e.textContent.trim()),menu:[...b.querySelectorAll('.pfmenu>.pfa')].map(e=>e.textContent.trim())}})()")
            bgs.append(R['bg'])
            chk(R['kind']==kind and not R['live'] and R['acts']==['more',cta,'Add'],f"{tag} {id}: chip {R['kind']}, status '{R['stat']}', row {R['acts']}")
            pg.locator('.pfmore>summary').tap();pg.wait_for_timeout(300)
            vis=pg.evaluate("(()=>{const m=document.querySelector('.pfmenu');const r=m.getBoundingClientRect();return [r.height>0,Math.round(r.top),Math.round(r.left),Math.round(r.right)]})()")
            chk(vis[0] and vis[2]>=0 and vis[3]<=390,f"{tag} {id}: ⋯ menu opens on screen {R['menu']} {vis}")
            if SH and id=='pp':pg.screenshot(path=f'/tmp/ks/d15e_menu_{tag}.png')
            pg.locator('.pfmenu [data-pfbd]').tap();pg.wait_for_timeout(900)
            chk(pg.evaluate("!!document.querySelector('.cbt')") and not pg.evaluate("document.querySelector('.pfmore').open"),f'{tag} {id}: Board opens from the menu, menu closes')
            pg.keyboard.press('Escape');pg.wait_for_timeout(500)
        chk(len(set(bgs))==1,f'{tag}: one card colour for every basket {set(bgs)}')
        # empty basket: performance sheet says what it will show
        go(pg,'basket-em',2600)
        has=pg.evaluate("!!document.querySelector('.pfpl,[data-pfperf],[data-stperf]')")
        if has:
            pg.locator('.pfpl,[data-pfperf]').first.tap();pg.wait_for_timeout(1500)
            Q=pg.evaluate("[...document.querySelectorAll('#intm .pfpc')].map(c=>[c.querySelector('h3').textContent.trim(),!!c.querySelector('.mpquiet')])")
            chk(len(Q)==4 and all(q[1] for q in Q),f'{tag} empty basket performance: {Q}')
            pg.keyboard.press('Escape');pg.wait_for_timeout(400)
        else:print('  (no performance link on an empty basket on phones)')
        # brand-new market preview: every card has a saying
        go(pg,'games',2800);pg.evaluate("document.querySelector('[data-mpempty]').click()");pg.wait_for_timeout(1800)
        C=pg.evaluate("[...document.querySelectorAll('#band .mppanel .mpcard')].map(c=>[(c.querySelector('.mph2')||{textContent:'grow'}).textContent.trim().slice(0,18),c.querySelector('.mpquiet')?c.querySelector('.mpquiet b').textContent:'-'])")
        chk(sum(1 for c in C if c[1]!='-')==8,f'{tag} brand-new market: {C}')
        if SH:
            pg.evaluate("document.querySelector('#band .mppanel .mpcard').scrollIntoView({block:'start'})");pg.wait_for_timeout(400);pg.screenshot(path=f'/tmp/ks/d15e_quiet_{tag}.png')
        pg.evaluate("document.querySelector('[data-mpempty]').click()");pg.wait_for_timeout(1200)
        print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    # desktop: empty basket aside
    ctx,pg,errs=page(b,False,False,INIT);pg.goto(BASE);pg.wait_for_timeout(1200);go(pg,'basket-em',3000)
    Q=pg.evaluate("[...document.querySelectorAll('.pfperf .pfpc')].map(c=>[c.querySelector('h3').textContent.trim(),!!c.querySelector('.mpquiet')])")
    chk(len(Q)==4 and all(q[1] for q in Q),f'desktop empty basket aside: {Q}')
    if SH:pg.screenshot(path='/tmp/ks/d15e_desk_empty.png')
    print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);b.close()
print('ALL PASS' if ok else 'SOME FAIL')
