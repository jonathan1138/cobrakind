import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
V=open('/home/claude/cobrakind/tools/mock/dec20bk/variants.js').read()
O='/tmp/mc/bk';os.makedirs(O,exist_ok=True)
W=int(os.environ.get('W',1290))
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for lt in (True,False):
        ctx,pg,errs=page(br,False,lt,INIT);gfonts.use(pg);pg.set_viewport_size({'width':W,'height':int(os.environ.get('H',1250))})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900)
        for lay in ('L0','L1','L2','L3'):
            go(pg,'#baskets',2500);r=pg.evaluate(V+f";bkMock('{lay}','0')");pg.wait_for_timeout(500)
            pg.screenshot(path=f"{O}/{lay}_{W}_{'l' if lt else 'k'}.png")
        for sp in ('B',):
            go(pg,'#home',1500);go(pg,'#baskets',2500);pg.evaluate(V+f";bkMock('L1','{sp}')");pg.wait_for_timeout(500);pg.screenshot(path=f"{O}/S{sp}_bk_{W}_{'l' if lt else 'k'}.png",clip={'x':0,'y':0,'width':W,'height':520})
            go(pg,'#markets',2500);pg.evaluate("(()=>{const s=document.createElement('style');s.textContent=`html body #app .w.hero.hubhd:is(#zz#zz#zz,div){box-sizing:border-box!important;width:auto!important;max-width:1132px!important;margin-left:auto!important;margin-right:auto!important;padding:26px 30px!important;margin-top:22px!important;border-radius:24px!important;background:linear-gradient(115deg,color-mix(in srgb,var(--cobra) 16%,var(--pg)) 0%,var(--pg) 55%,color-mix(in srgb,var(--kind) 15%,var(--pg)) 100%)!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.1)!important}`;document.head.appendChild(s)})()");pg.wait_for_timeout(400)
            pg.screenshot(path=f"{O}/S{sp}_mk_{W}_{'l' if lt else 'k'}.png",clip={'x':0,'y':0,'width':W,'height':520})
        print(lt,[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
    br.close()
