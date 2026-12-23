# Recent tab scroll: frame times for variants (css override / init js), started soon after the tab opens and again after settle
exec(open('/tmp/bk/bx.py').read().split('\nT=r"""')[0])
import sys,statistics
V={'now':('',''),
   'nopev':('#app,#band{pointer-events:none!important}',''),
   'nopane':('html[data-theme=light]::after{display:none!important}',''),
   'nofilt':('html[data-theme=light] body *{filter:none!important}',''),
   'neither':('html[data-theme=light]::after{display:none!important}html[data-theme=light] body *{filter:none!important}',''),
   'htmlflt':('html[data-theme=light]::after{display:none!important}html[data-theme=light]{filter:invert(1) hue-rotate(180deg)}',''),
   'nohtmlhas':('JS:for(const sh of document.styleSheets){let r;try{r=sh.cssRules}catch(e){continue}for(let i=r.length-1;i>=0;i--){if(/html:has\(/.test(r[i].selectorText||""))sh.deleteRule(i)}}',''),
   'noallhas':('JS:for(const sh of document.styleSheets){let r;try{r=sh.cssRules}catch(e){continue}for(let i=r.length-1;i>=0;i--){if(/:has\(/.test(r[i].selectorText||""))sh.deleteRule(i)}}',''),
   'nocv':('html body #app .mprec .bkexr{content-visibility:visible!important}',''),
   'noidle':('','window.requestIdleCallback=()=>0;'),
   'noanim':('html body *{animation:none!important;transition:none!important}',''),
}
LIGHT='light' in sys.argv
pick=[a for a in sys.argv[1:] if a!='light'] or list(V)
def run(b,css,js,early):
    ctx,pg,errs=page(b,False,LIGHT,SEED+';'+IMG+W)
    if js:pg.add_init_script(js)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1000);go(pg,'#games',3000)
    if css.startswith('JS:'):pg.evaluate('()=>{'+css[3:]+'}')
    elif css:pg.add_style_tag(content=css)
    pg.evaluate("(()=>{const t=[...document.querySelectorAll('#app .mptabs button')].find(b=>/Recent/.test(b.textContent));t&&t.click()})()")
    pg.wait_for_timeout(400 if early else 4000)
    pg.evaluate("()=>{window.__F=[];let l=performance.now();const f=t=>{__F.push(t-l);l=t;if(__F.length<600)requestAnimationFrame(f)};requestAnimationFrame(f)}")
    pg.mouse.move(640,500)
    for i in range(45):pg.mouse.wheel(0,110);pg.wait_for_timeout(25)
    for i in range(20):pg.mouse.wheel(0,-110);pg.wait_for_timeout(25)
    pg.wait_for_timeout(500)
    F=pg.evaluate('__F')[2:];ctx.close()
    return sum(1 for x in F if x>34),sum(x for x in F if x>17),round(max(F))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for k in pick:
        for early in (True,False):
            R=[run(b,*V[k],early) for _ in range(2)]
            print(f"{k:7} {'early' if early else 'late '} long>34:{[r[0] for r in R]} slowms:{[round(r[1]) for r in R]} max:{[r[2] for r in R]}",flush=True)
    b.close()
