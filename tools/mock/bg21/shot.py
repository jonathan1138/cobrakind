import sys,io,os;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
from PIL import Image
IMGI="Object.defineProperty(window,'CK_IMG',{value:{base:'http://ck.test/testimg'},writable:false,configurable:false});try{localStorage.removeItem('ck-imgp')}catch(e){}"
WIDE=open('/home/claude/cobrakind/tools/mock/bg21/wide.webp','rb').read()
BASECSS="@media(max-width:760px){html body #app .ghead>.hasdrw.rok:is(#zz#zz#zz#zz#zz#zz,div){align-self:stretch!important;display:flex!important;align-items:center;justify-content:center}}"
OPT={
 'now':'',
 'A':BASECSS,
 'B':BASECSS+"@media(max-width:760px){html body #app .ghead:has(>.hasdrw.rok.mkw):is(#zz#zz#zz#zz,div){grid-template-columns:60% minmax(0,1fr)!important}}",
 'C':BASECSS+"@media(max-width:760px){html body #app .ghead>.hasdrw.rok:is(#zz#zz#zz#zz#zz#zz,div){padding:0!important}html body #app .ghead>.hasdrw.rok>img.rimg:is(#zz#zz#zz#zz#zz#zz#zz,img){width:100%!important;height:100%!important;max-height:none!important;object-fit:cover!important;border-radius:0}}",
}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    out=[]
    for k,css in OPT.items():
        ctx,pg,errs=page(b,True,False,IMGI)
        pg.route('**/testimg/**',lambda r:r.fulfill(status=200,body=WIDE,headers={'content-type':'image/webp'}))
        pg.goto(BASE+'#home');pg.wait_for_timeout(1000);go(pg,'#pm-1267',3000)
        pg.evaluate("(c)=>{const s=document.createElement('style');s.textContent=c;document.head.appendChild(s);const h=document.querySelector('body>#app .ghead>.hasdrw');h&&h.classList.add('mkw')}",css);pg.wait_for_timeout(500)
        p=f'/home/claude/cobrakind/tools/mock/bg21/{k}.png';pg.screenshot(path=p);out.append((k,p));ctx.close()
    b.close()
ims=[Image.open(p).crop((0,0,780,1180)).resize((390,590)) for k,p in out]
S=Image.new('RGB',(400*len(ims),620),'white')
from PIL import ImageDraw
d=ImageDraw.Draw(S)
for i,(im,(k,_)) in enumerate(zip(ims,out)):S.paste(im,(i*400,30));d.text((i*400+8,8),{'now':'Now (after revert)','A':'A: panel fills the height','B':'B: wider column (60/40)','C':'C: picture fills the panel (crops)'}[k],fill='black')
S.save('/home/claude/cobrakind/tools/mock/bg21/mock.png')
