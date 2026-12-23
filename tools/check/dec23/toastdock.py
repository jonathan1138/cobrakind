# (JD, Dec 23 17:04) a toast while a docked sheet covers the header: it sits where the header bar is, placed on the page (absolute),
# never pinned at the screen's top (iPhone colours its status bar from pinned things). Also the normal in-header case.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image
F=[];S=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);pg.goto(BASE+'#coll-mystuff');pg.wait_for_timeout(3000)
        pg.evaluate("toast('Saved what you paid')");pg.wait_for_timeout(500)
        a=pg.evaluate("()=>{const t=document.getElementById('toast');return [t.parentNode.className,getComputedStyle(t).position]}");print('normal',a)
        if a[0]!='cktw':F.append(('normal',a))
        pg.wait_for_timeout(2500)
        # dock the sheet
        for i in range(12):pg.mouse.wheel(0,400);pg.wait_for_timeout(120)
        pg.wait_for_timeout(800)
        cov=pg.evaluate("()=>{const h=document.querySelector('body>header').getBoundingClientRect(),x=document.elementFromPoint(h.left+h.width/2,h.top+h.height/2);return [Math.round(h.top),Math.round(h.bottom),x&&x.className.slice(0,40),!!document.querySelector('body>header').contains(x),scrollY]}");print(' docked',cov)
        pg.evaluate("toast('Saved what you paid')");pg.wait_for_timeout(500)
        d=pg.evaluate("()=>{const t=document.getElementById('toast'),r=t.getBoundingClientRect();return [t.parentNode.tagName,getComputedStyle(t).position,Math.round(r.top),Math.round(r.bottom),getComputedStyle(t).opacity]}");print(' toast',d,errs[:1])
        if not cov[3] and (d[1]=='fixed' or abs(d[2]-cov[0])>2):F.append(('dock',cov,d))
        pg.screenshot(path='/tmp/td.png',clip={'x':0,'y':0,'width':390,'height':260});S.append(Image.open('/tmp/td.png').copy());ctx.close()
im=Image.new('RGB',(S[0].width*2+10,S[0].height),'red');im.paste(S[0],(0,0));im.paste(S[1],(S[0].width+10,0));im.save('/tmp/toastdock.png')
print('FAILS',len(F),F)
