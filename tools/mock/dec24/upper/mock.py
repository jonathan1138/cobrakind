# Mock only: ways to lift the item page's upper card (.ghead) off the page, dark and light, phone.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
import io
from PIL import Image,ImageDraw
D='/home/claude/cobrakind/tools/mock/dec24/upper/'
Z='#zz'*50
G=f"html body #app .ghead:is({Z},div)"
def inner(seg,pill):return f"html body #app .ghead .modesw.giseg:is({Z},div){{background:{seg}!important}}html body #app .ghead .pill.on:is({Z},button){{background:{pill}!important}}"
VS=[('now  s1 #151D2E',''),
 ('A  the old navy #18223A',G+"{background:light-dark(#FFFFFF,#18223A)!important}"),
 ('B  s2 #1C2538, its tab track sunk to the page colour, chosen chips s3',G+"{background:light-dark(#FFFFFF,var(--n-s2))!important}"+inner('light-dark(var(--n-s2),var(--n-bg))','light-dark(var(--n-s2),var(--n-s3))')),
 ('C  s1 with a hairline edge and a soft shadow',G+"{box-shadow:inset 0 0 0 1px var(--n-line),0 10px 30px -18px light-dark(rgba(14,21,36,.35),rgba(0,0,0,.9))!important}"),
 ('D  s2 + hairline edge (B and C together)',G+"{background:light-dark(#FFFFFF,var(--n-s2))!important;box-shadow:inset 0 0 0 1px var(--n-line),0 10px 30px -18px light-dark(rgba(14,21,36,.35),rgba(0,0,0,.9))!important}"+inner('light-dark(var(--n-s2),var(--n-bg))','light-dark(var(--n-s2),var(--n-s3))'))]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for L in (False,True):
        cells=[]
        for n,css in VS:
            ctx,pg,errs=page(b,True,L,SEED+';'+IMG+W)
            pg.goto('http://ck.test/index.html#pm-1062');pg.wait_for_timeout(3200)
            if css:pg.add_style_tag(content=css);pg.wait_for_timeout(200)
            cells.append((n,Image.open(io.BytesIO(pg.screenshot(clip={'x':0,'y':55,'width':390,'height':600}))).resize((390,600))));ctx.close()
        o=Image.new('RGB',(len(cells)*400+10,650),'#8a8a8a');d=ImageDraw.Draw(o)
        for k,(n,i) in enumerate(cells):o.paste(i,(10+k*400,40));d.text((14+k*400,6),n[:60],fill='white');d.text((14+k*400,20),n[60:],fill='white')
        o.save(D+('light' if L else 'dark')+'.png')
