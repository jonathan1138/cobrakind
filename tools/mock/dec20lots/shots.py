# Dec 20 mock shots: Lots vs Individual listings (needs zz_mock.html = index.html with window.__ckEval)
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
INIT+=open('/tmp/mc/pre.js').read();RUN=open('/tmp/mc/lots_run.js').read()
B=BASE.replace('index.html','')
if not B.endswith('/'):B=B.rsplit('/',1)[0]+'/'
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for lt in (True,False):
        ctx,pg,errs=page(br,False,lt,INIT);gfonts.use(pg);pg.set_viewport_size({'width':1290,'height':1000})
        pg.goto(B+'zz_mock.html#home');pg.wait_for_timeout(900);go(pg,'#baskets',2500)
        for v in (os.environ.get('V','lsale,lwant,isell,iwant').split(',') if lt else os.environ.get('VK','lsale,isell').split(',')):
            go(pg,'#home',800);go(pg,'#baskets',2200);pg.evaluate("document.querySelector('[data-bmv=%s]').click()"%('want' if v=='lwant' else 'sale'));pg.wait_for_timeout(700)
            print(pg.evaluate(RUN+f";lotsMock('{v}')"));pg.wait_for_timeout(500)
            pg.evaluate("document.querySelector('.bkrow3').scrollIntoView()");pg.evaluate("scrollBy(0,-70)");pg.wait_for_timeout(300)
            pg.screenshot(path=f"/tmp/mc/lm_{v}_{'l' if lt else 'k'}.png")
        print(lt,[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
    br.close()
