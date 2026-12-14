import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
R=['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','pm:829','g:nes:334','g:nes:1100','g:snes:394','g:snes:1561','g:atari2600:7','g:atari2600:25','g:atari2600:62']
mk=lambda i,n,rs,side='have',extra={}:{'id':i,'name':n,'desc':'','side':side,'vis':'private','created':1,'items':[{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1} for r in rs],**extra}
colls=[mk('mystuff','All my stuff',R,extra={'all':1}),mk('zb','Zelda basket',R[:8]),mk('wl','Rocky collection',R[:3],'want')]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
M="""(()=>{const p=document.querySelector('.pfh'),b=document.querySelector('.pfb'),h=document.querySelector('body>header');const r=p.getBoundingClientRect(),c=b.getBoundingClientRect(),cs=getComputedStyle(p);
return {cls:p.className,top:Math.round(r.top),hdr:Math.round(h.getBoundingClientRect().bottom),cardBottom:Math.round(c.bottom),gap:Math.round(r.top-c.bottom),bw:cs.borderTopWidth,rad:cs.borderTopLeftRadius,pl:Math.round(r.left),cl:Math.round(c.left),pw:Math.round(r.width),cw:Math.round(c.width)}})()"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for W in (393,340):
     for LT in [True,False]:
        t=('l' if LT else 'k')+str(W);ctx,pg,errs=page(b,True,LT,INIT);pg.set_viewport_size({'width':W,'height':844})
        for id in ['mystuff','zb','wl']:
            pg.goto(BASE+'#basket-'+id);pg.wait_for_timeout(2800)
            print(t,id,'rest',pg.evaluate(M));pg.screenshot(path='/tmp/ks/d2_%s_%s_rest.png'%(t,id))
            pg.evaluate("window.scrollTo(0,150)");pg.wait_for_timeout(300)
            pg.wait_for_timeout(500);print(t,id,'mid ',pg.evaluate(M));pg.screenshot(path='/tmp/ks/d2_%s_%s_mid.png'%(t,id))
            pg.mouse.wheel(0,3000);pg.wait_for_timeout(1500);print(t,id,'dock',pg.evaluate(M));pg.screenshot(path='/tmp/ks/d2_%s_%s_dock.png'%(t,id))
            pg.mouse.wheel(0,-3000);pg.wait_for_timeout(1500);print(t,id,'back',pg.evaluate(M))
        print([e for e in errs if 'ERR_FAILED' not in e][:2]);ctx.close()
