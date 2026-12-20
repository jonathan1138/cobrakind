# Dec 19 late: screenshot helper. Args: out hash [js] ; env D=desk|phone, L=light|dark, W=width, CLIP=selector
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
out,h=sys.argv[1],sys.argv[2];JS=sys.argv[3] if len(sys.argv)>3 else ''
INIT+=os.environ.get('PRE','');ph=os.environ.get('D')=='phone';lt=os.environ.get('L','light')=='light'
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(br,ph,lt,INIT);gfonts.use(pg)
    if not ph:pg.set_viewport_size({'width':int(os.environ.get('W',1227)),'height':int(os.environ.get('H',900))})
    pg.goto(BASE+'#home');pg.wait_for_timeout(900)
    go(pg,h,3000)
    for step in [x for x in JS.split('@@') if x.strip()]:
        r=pg.evaluate(step);pg.wait_for_timeout(int(os.environ.get('MS',1200)))
        if r is not None:print('JS->',r)
    c=os.environ.get('CLIP')
    if c:pg.locator(c).first.screenshot(path=out)
    else:pg.screenshot(path=out)
    e=[x for x in errs if 'ERR_FAILED' not in x];print('errs',e[:3]);ctx.close();br.close()
