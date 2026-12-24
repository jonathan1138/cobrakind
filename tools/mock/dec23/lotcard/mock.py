exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
D='tools/mock/dec23/lotcard/'
BASEC=open(D+'base.css').read()
Z='#zz#zz#zz#zz#zz#zz#zz#zz#zz'
X=f'''html body #app .pfw.mockl .pfb .pfacts>.pfadd:is({Z},button){{background:transparent!important;border:1px solid rgba(255,255,255,.3)!important;color:#67E8F9!important;height:44px;box-shadow:none!important}}
html body #app .pfw.mockl .pfb .pfacts>.pfadd>span:is({Z},span){{background:none!important;color:inherit!important;width:auto;height:auto}}
html body #app .pfw.mockl .pfb .pfacts>.pfob.rd:is({Z},button){{color:#FB7185!important;justify-content:center}}
html body #app .pfw.mockl .pfb .pfacts>.pfob:is({Z},button){{justify-content:center}}
html body #app .pfw.mockl .pflist>.pfr:is({Z},div){{background:#1D2A4B!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.08)!important}}
html body #app .pfw.mockl .pflist>.pfr>.pfrf:is({Z},div){{background:#1D2A4B!important}}
html body #app .pfw.mockl .pfb .pfn>.pfcnt:is({Z},span){{color:var(--lotc,#67E8F9);font:inherit;margin-left:10px}}
html body #app .pfw.mockl .pfb:is({Z},section){{background:var(--lotbg)!important}}
@media(max-width:760px){{
 html body #app .pfw.mockl .pfb:is({Z},section){{padding:22px 20px 20px!important}}
 html body #app .pfw.mockl .pfb .pft:is({Z},div){{display:grid!important;grid-template-columns:minmax(0,1fr) auto;align-items:center!important;row-gap:8px}}
 html body #app .pfw.mockl .pfb .pftx:is({Z},div){{display:contents!important}}
 html body #app .pfw.mockl .pfb .pftr:is({Z},div){{grid-column:2;grid-row:1}}
 html body #app .pfw.mockl .pfb .pfk:is({Z},p){{grid-column:1;grid-row:1;margin:0!important;overflow:hidden;text-overflow:ellipsis}}
 html body #app .pfw.mockl .pfb .pfn:is({Z},h1){{grid-column:1/3;grid-row:2;white-space:nowrap}}
 html body #app .pfw.mockl .pfb .pfk:is({Z},p){{white-space:nowrap;margin-bottom:6px!important}}
 html body #app .pfw.mockl .pfb .pfn:is({Z},h1){{font-size:26px!important;margin:0!important}}
 html body #app .pfw.mockl .pfb .pfv:is({Z},div){{margin-top:18px!important;align-items:end}}
 html body #app .pfw.mockl .pfb .pfpl:is({Z},button){{display:none!important}}
 html body #app .pfw.mockl .pfb .pfacts:is({Z},div){{margin-top:22px!important}}
 html body #app .pfw.mockl .pfb .pfacts>.pfob,html body #app .pfw.mockl .pfb .pfacts>.pfadd{{height:46px!important}}
}}'''
JS=r"""(o)=>{document.querySelector('.pfw').classList.add('mockl');const card=document.querySelector('.pfb');card.style.setProperty('--lotbg',o.bg);card.style.setProperty('--lotc',o.c);
const tr=card.querySelector('.pftr'),ac=card.querySelector('.pfacts');const more=ac.querySelector('.pfmore');if(more)tr.insertBefore(more,tr.querySelector('.pfgear'));
ac.querySelector('.pfico').style.display='none';
const k=card.querySelector('.pfk');k.innerHTML='<span class="pfstat on"><i aria-hidden="true"></i>Live · asking $9,000</span>';
const n=card.querySelector('.pfn');n.innerHTML='Pinball lot<span class="pfcnt">2 items</span>';
const ed=ac.querySelector('.pfedit'),pu=ac.querySelector('.pull');
ed.className='pfa pfob';ed.innerHTML='<span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20h4L19 9l-4-4L4 16z"/></svg></span>Edit lot';
pu.className='pfa pfob rd';pu.innerHTML='Cancel lot';}"""
OPTS=[('1 Deep teal','linear-gradient(160deg,#0F5262,#0A2731)','#67E8F9'),('2 Plum','linear-gradient(160deg,#4E2356,#23112A)','#67E8F9'),('3 Indigo','linear-gradient(160deg,#3A3283,#191540)','#67E8F9'),
      ('4 Forest','linear-gradient(160deg,#1E5240,#0D2A20)','#67E8F9'),('5 Graphite','linear-gradient(160deg,#3B4352,#1B2029)','#67E8F9'),('6 Oxblood','linear-gradient(160deg,#5E2130,#2A0D15)','#67E8F9')]
import sys
from PIL import Image,ImageDraw
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    tiles=[]
    for name,bg,c in OPTS:
        ctx,pg,errs=page(b,False,False,SEED+';'+IMG+W);pg.set_viewport_size({'width':1300,'height':760});pg.goto(BASE+'#basket-lt');pg.wait_for_timeout(2200)
        pg.add_style_tag(content=BASEC+X);pg.evaluate(JS,{'bg':bg,'c':c});pg.wait_for_timeout(300)
        r=pg.evaluate("(()=>{const r=document.querySelector('.pfb').getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
        p=D+'d_'+name[0]+'.png';pg.screenshot(path=p,clip={'x':r[0]-12,'y':r[1]-12,'width':r[2]+24,'height':r[3]+24});tiles.append((name,p))
        if name[0]=='1':
            pg.screenshot(path=D+'desk_full.png',clip={'x':70,'y':85,'width':740,'height':560})
        ctx.close()
    ims=[Image.open(p) for _,p in tiles];w,h=ims[0].size
    o=Image.new('RGB',(w*2+30,(h+36)*3+10),'#0B1020');d=ImageDraw.Draw(o)
    for i,(nm,_) in enumerate(tiles):
        x=10+(i%2)*(w+10);y=10+(i//2)*(h+36);d.text((x+4,y+4),nm,fill='white');o.paste(ims[i],(x,y+24))
    o.save(D+'colours.png')
    ph=[]
    for name,bg,c in OPTS[:1]:
        ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#basket-lt');pg.wait_for_timeout(2200)
        pg.screenshot(path=D+'phone_now.png')
        pg.add_style_tag(content=BASEC+X);pg.evaluate(JS,{'bg':bg,'c':c});pg.wait_for_timeout(300);pg.screenshot(path=D+'phone_new.png')
    a=Image.open(D+'phone_now.png');bb=Image.open(D+'phone_new.png')
    o=Image.new('RGB',(a.width*2+20,a.height+50),'#888');o.paste(a,(0,50));o.paste(bb,(a.width+20,50));d=ImageDraw.Draw(o);d.text((10,15),'Now',fill='black');d.text((a.width+30,15),'New (colour 1)',fill='black');o=o.resize((o.width//2,o.height//2));o.save(D+'phone.png')
