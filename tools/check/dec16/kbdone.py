# Dec 16: the keyboard Done button shows above the keyboard in the game finder (top is measured from the visual viewport)
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg)
        pg.goto(BASE+'#games');pg.wait_for_timeout(3000)
        pg.evaluate("document.querySelector('[data-deal=a]').click()");pg.wait_for_timeout(1200)
        pg.evaluate("const i=document.querySelector('#intm input, .sheet.find input');i.focus()");pg.keyboard.type('Front line');pg.wait_for_timeout(1200)
        r=pg.evaluate("(()=>{const b=document.getElementById('kbdone');const r=b.getBoundingClientRect();return {hidden:b.hidden,top:r.top|0,bottom:r.bottom|0,vh:visualViewport.height|0,el:document.elementFromPoint(r.left+r.width/2,r.top+r.height/2)===b||b.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2))}})()")
        print(light,r)
        if r['hidden'] or r['bottom']>r['vh'] or not r['el']:F+=1
        pg.screenshot(path='/tmp/ks/kb_%s.png'%('l' if light else 'd'))
        pg.click('#kbdone');pg.wait_for_timeout(300)
        a=pg.evaluate("[document.activeElement.tagName,document.getElementById('kbdone').hidden]");print('after',a)
        if a[0]=='INPUT' or not a[1]:F+=1
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
