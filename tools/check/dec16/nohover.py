# Dec 17 (JD): a tapped row must not stay highlighted after the finger lifts. Touch screens drop every :hover style; desktop keeps them
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
CNT="(()=>{let n=0;const w=g=>{let R;try{R=g.cssRules}catch(e){return}for(const r of R){if(r.selectorText!=null){if(r.selectorText.includes(':hover'))n++}else if(r.cssRules)w(r)}};for(const s of document.styleSheets)w(s);return [n,matchMedia('(hover:none)').matches]})()"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in [True,False]:
        ctx,pg,errs=page(b,phone,True,'');gfonts.use(pg)
        pg.goto(BASE+'#home');pg.wait_for_timeout(2500);c=pg.evaluate(CNT);print('phone' if phone else 'desk','hover rules left',c)
        if phone and c[0]!=0:F+=1
        if not phone and c[0]<50:F+=1
        if phone:
            sel="body>#app .gpanel a.cat.go"
            bg0=pg.evaluate(f"getComputedStyle(document.querySelectorAll('{sel}')[3]).backgroundColor")
            pg.hover(f"{sel} >> nth=3");pg.wait_for_timeout(200)
            bg1=pg.evaluate(f"getComputedStyle(document.querySelectorAll('{sel}')[3]).backgroundColor");print(' row bg',bg0,'pointer resting on it',bg1)
            if bg0!=bg1:F+=1
        F+=len([x for x in errs if 'ERR_FAILED' not in x]);ctx.close()
    b.close()
print('FAILS',F)
