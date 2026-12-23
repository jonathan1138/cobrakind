# Mock (JD, Dec 23 16:16 "in dark mode it feels off / seems to just blend in"): the What did you pay? sheet, now vs three ways to lift it,
# dark and light. Injected into the real sheet.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image,ImageDraw,ImageFont
OUT='tools/mock/dec23/'
JS=r"""([v,light])=>{const I='!important;';const st=document.createElement('style');let c='';
const S='html body #intm .sheet.pdsheet:is(#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz,div)';
const D=light?{sheet:'#FFFFFF',edge:'rgba(0,0,0,.10)',dim:'rgba(20,24,32,.45)',field:'#F2F3F6',fieldb:'rgba(0,0,0,.14)',ref:'#F7F4EC',band:'#F5F6F8',acc:'#A35A00',hair:'rgba(0,0,0,.08)'}
 :{sheet:'#1B2540',edge:'rgba(255,255,255,.16)',dim:'rgba(2,5,12,.62)',field:'#0E1524',fieldb:'rgba(255,255,255,.18)',ref:'#232F50',band:'#223052',acc:'#F5B82E',hair:'rgba(255,255,255,.10)'};
if(v!=='now'){c+=`html body #intm:is(#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz#zz,div){background:${D.dim}!important;-webkit-backdrop-filter:blur(3px)!important;backdrop-filter:blur(3px)!important}
${S}{background:${D.sheet}!important;border:1px solid ${D.edge}!important;border-bottom:0!important;box-shadow:0 -10px 40px rgba(0,0,0,${light?.18:.55})!important}
${S} .sheetft{background:${D.sheet}!important;border-top:1px solid ${D.hair}!important}
${S} .pdref{background:${D.ref}!important}`}
if(v==='B'||v==='C'){c+=`${S} .pdrow{background:${D.field}!important;border:1px solid ${D.fieldb}!important;border-radius:18px!important;padding:8px!important;margin:14px 0 12px!important}
${S} .pdrow .pprice{border-bottom:0!important;box-shadow:none!important}
${S} .pdrow .pprice *{border-bottom-color:transparent!important}`}
if(v==='C'){c+=`${S}::before{content:'';position:absolute;left:0;right:0;top:0;height:4px;border-radius:20px 20px 0 0;background:${D.acc}}
${S} .sheethd{background:${D.band}!important;margin:-18px -18px 0!important;padding:22px 18px 12px!important;border-radius:20px 20px 0 0}
${S} .pditem{background:${D.band}!important;margin:0 -18px!important;padding:4px 18px 16px!important;border-bottom:1px solid ${D.hair}!important}`}
st.textContent=c;document.head.appendChild(st)}"""
def sheet(items,out,cols):
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
    ims=[(t,Image.open(f)) for t,f in items];w=max(i.width for _,i in ims)
    rows=[ims[i:i+cols] for i in range(0,len(ims),cols)];H=sum(max(i.height for _,i in r)+60 for r in rows)
    S=Image.new('RGB',(w*cols+20*(cols-1),H),(255,255,255));d=ImageDraw.Draw(S);y=0
    for r in rows:
        x=0
        for t,i in r:d.text((x+8,y+14),t,fill=(20,20,20),font=F);S.paste(i,(x,y+56));x+=w+20
        y+=max(i.height for _,i in r)+60
    S.save(out)
L=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        for v in ['now','A','B','C']:
            ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);pg.goto(BASE+'#coll-mystuff');pg.wait_for_timeout(3000)
            pg.evaluate("[...document.querySelectorAll('.pfr [data-pfpaid]')][1].click()");pg.wait_for_timeout(900)
            pg.evaluate("()=>{const i=document.querySelector('#intm .pprice input');if(i){i.value='4075';i.dispatchEvent(new Event('input',{bubbles:true}))}}");pg.wait_for_timeout(300)
            pg.evaluate("document.activeElement&&document.activeElement.blur()");pg.wait_for_timeout(300)
            if v!='now':pg.evaluate(JS,[v,light]);pg.wait_for_timeout(250)
            f=OUT+f"paid-{'l' if light else 'd'}{v}.png";pg.screenshot(path=f,clip={'x':0,'y':300,'width':390,'height':544});L.append(f);ctx.close()
names={'now':'Now','A':'A  lifted sheet','B':'B  lifted + boxed price','C':'C  B + gold top band'}
sheet([(('Dark ' if 'paid-d' in f else 'Light ')+names[f.split('-')[-1][1:-4]],f) for f in L],OUT+'paidsheet.png',4)
