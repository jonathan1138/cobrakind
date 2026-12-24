"""Every page, both modes, phone + desktop: screenshot old (CKROOT=/tmp/oldroot) vs new side by side, plus page errors.
python3 tools/check/revamp/crawl.py OUT_DIR [routes...]   (default: the full list below)"""
import sys,os,io,json,re,subprocess
OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True)
R=sys.argv[2:] or ['home','games','m-aggregator','pinball','cars','funko','pokemon','mtg','lego','coins','bullion','otcg','phones','arcade','handheld',
 'g-nes-46','pm-1062','arc-pacman','phone-nokia-3310','@item:cars','@item:funko','@item:pokemon','@item:mtg','@item:lego','@item:coins','@item:bullion','@item:otcg','@item:handheld',
 '@post','baskets','basket-mystuff','basket-lt','watchlist','messages','@thread','me-posts','me-deals','me','search','@search:zelda','start','welcome','new-market','jobs','collections','admin','@menu','@sheet:a','@sheet:b','@ticket']
ITEM=re.compile(r'^#(g|pm|car|fk|fxi|pkmn|mtgc|lgs|lgf|cn|bu|ot|hh|phone|arc|c)-')
def run(root,mode,routes):
    env=dict(os.environ,CKROOT=root)
    code='''
import sys,json,io;sys.path.insert(0,'/tmp/bk');exec(open('/tmp/bk/bx.py').read().split('\\ntag=')[0])
mode,routes,out,tag=sys.argv[1],json.loads(sys.argv[2]),sys.argv[3],sys.argv[4]
ph=mode[0]=='p';lt=mode[1]=='l'
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    WL="try{localStorage.setItem('ck-watch',JSON.stringify([{ref:'g:nes:46',c:1,e:0,at:1,t:'Adventures of Lolo 2',cat:'nes'},{ref:'pm:1062',c:1,e:0,at:2,t:'Gorgar'},{ref:'g:snes:1674',c:1,e:0,at:3,t:'Zelda'}]))}catch(e){}"
    ctx,pg,errs=page(b,ph,lt,SEED+';'+IMG+W+';'+WL)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    for r in routes:
        n=r.replace('@','_').replace(':','_')
        try:
            if r.startswith('@item:'):
                go(pg,'#'+r[6:],2200)
                h=pg.evaluate("()=>{const a=[...document.querySelectorAll('main a[href^=\\"#\\"]')].map(x=>x.getAttribute('href')).find(x=>/^#(g|pm|car|fk|fxi|pkmn|mtgc|lgs|lgf|cn|bu|ot|hh|phone|arc|c)-/.test(x));return a||''}")
                if h:go(pg,h,2500)
            elif r=='@post':
                go(pg,'#g-nes-46',2500);pg.click('.hmc.b.dpc');pg.wait_for_timeout(2500)
            elif r=='@thread':
                go(pg,'#messages',2000);h=pg.evaluate("()=>{const a=document.querySelector('a[href^=\\"#messages-\\"]');return a?a.getAttribute('href'):''}")
                if h:go(pg,h,2200)
            elif r.startswith('@search:'):
                go(pg,'#search',1500);pg.fill('input[type=search]',r[8:]);pg.wait_for_timeout(1800)
            elif r=='@menu':
                go(pg,'#home',1500);pg.click('.hamb');pg.wait_for_timeout(1200)
            elif r.startswith('@sheet:'):
                go(pg,'#g-nes-46',2500);pg.click('[data-act=%s]'%r[7:]);pg.wait_for_timeout(1500)
            elif r=='@ticket':
                go(pg,'#g-nes-46',2500);pg.click('.hmc.a.dpc');pg.wait_for_timeout(2000)
            else:go(pg,'#'+r,2300)
        except Exception as e:errs.append('NAV '+r+' '+str(e)[:120])
        pg.screenshot(path=f'{out}/{tag}_{mode}_{n}.png')
        pg.keyboard.press('Escape');pg.wait_for_timeout(200)
    print(json.dumps([e for e in errs if 'ERR_FAILED' not in e and '404' not in e][:20]))
'''
    p=subprocess.run(['python3','-c',code,mode,json.dumps(routes),OUT,'old' if root!='/home/claude/cobrakind' else 'new'],env=env,capture_output=True,text=True,timeout=3000)
    return p.stdout.strip().splitlines()[-1:] ,p.stderr[-800:] if p.returncode else ''
if __name__=='__main__':
    modes=os.environ.get('MODES','dd,dl,pd,pl').split(',')
    olds=os.environ.get('OLD','1')=='1'
    for m in modes:
        e=run('/home/claude/cobrakind',m,R);print(m,'new',e)
        if olds:print(m,'old',run('/tmp/oldroot',m,R))
