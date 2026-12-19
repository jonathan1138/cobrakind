# Dec 19: the listing ribbon says "Your Want" / "Your For Sale" on your own posts, "They Want This" / "For Sale" on others'
# Uses viewPost's ck-lastpost fallback to open a post of each kind.
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
CASES=[('want',1,'Your Want'),('have',1,'Your For Sale'),('want',0,'They Want This'),('have',0,'For Sale')]
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone,light in ((True,False),(False,True)):
        ctx,pg,errs=page(b,phone,light,'');gfonts.use(pg)
        if not phone: pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(2500)
        for k,(side,mine,want) in enumerate(CASES):
            key=f'zzrib{k}{int(phone)}'
            x={'key':key,'t':'EarthBound','side':side,'tags':[],'href':'#g-snes-1887','price':300,'open':0,'d':12}
            if mine:x['mine']=1
            pg.evaluate("x=>localStorage.setItem('ck-lastpost',JSON.stringify(x))",x)
            pg.evaluate(f"location.hash='#post-{key}'");pg.wait_for_timeout(2200)
            got=pg.evaluate("(()=>{const r=document.querySelector('#app .pprib');return r?r.textContent:'-'})()")
            ok=got==want;F+=0 if ok else 1
            print('phone' if phone else 'desk',side,'mine' if mine else 'other',repr(got),'OK' if ok else 'FAIL')
            if k<2: pg.screenshot(path=f"/tmp/ks/rib_{'P' if phone else 'D'}_{k}.png")
        print([e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
    b.close()
print('FAILS',F)
