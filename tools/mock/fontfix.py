# Dec 19 font / size mocks (no app changes): the first button-and-text audit's items, each as a close-up before | after on phone
# and desktop (light). The "after" is CSS/JS injected in the browser only. Writes /tmp/simp/font/Font <k>.png
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
from PIL import Image,ImageDraw,ImageFont
os.makedirs('/tmp/simp/font',exist_ok=True)
P=dict((n,(r,a)) for n,r,a in PAGES)
S=lambda css:"(css=>{const s=document.createElement('style');s.id='mk';s.textContent=css;document.head.appendChild(s)})(%s)"%json.dumps(css)
M=[
 ('1','Chat list tabs (desktop): "Done Deals" wraps, Collapse all crowds',
  ['Now: Active / Done Deals 13.5px, 50px tall (the label wraps to two lines); Collapse all 12px, 30px.',
   'New: one line each, 12.5px, 32px tall; Collapse all 11.5px, 28px. Phone unchanged (it already fits).'],
  [('desk','chat','.thl .thlsw','.thl .thlsw')],
  "html body #app .thl .thlsw .seg.arcsw>button:is(#zz,button){white-space:nowrap!important;font-size:12.5px!important;height:32px!important;min-height:32px!important;padding:0 11px!important;line-height:1!important} html body #app .thl .thlsw .seg.arcsw>button small{font-size:11px!important} html body #app .thl .thlsw .xall:is(#zz,button){height:28px!important;font-size:11.5px!important;padding:0 10px!important;white-space:nowrap}",''),
 ('2','Item info bar on Reviews (phone): labels run together',
  ['Now: four 11px labels; "Don\'t recommend" runs into "Verdict"; "Very positive" 12px bold under 16px numbers.',
   'New: "Don\'t recommend" → "Don\'t"; labels 11px stay; "Very positive" 13px. Desktop unchanged (it fits).'],
  [('phone','item-reviews','.ghead','.ghead>.figs'),('desk','item-reviews','.ghead','.ghead>.figs')],
  "@media(max-width:760px){html body #app .ghead>.figs .vtxt:is(#zz,span){font-size:13px!important}}",
  "(()=>{if(innerWidth>760)return;document.querySelectorAll('#app .ghead>.figs p').forEach(p=>{if(p.textContent.trim()===\"Don't recommend\")p.textContent=\"Don't\"})})()"),
 ('3','Price box on the post and offer sheets',
  ['Now (phone): "$" 26px beside the 16px number, a white box behind the number; "Step" 8.5px; price tiles 8.5px labels / 11px amounts.',
   'New (phone): "$" 18px; "Step $1" 11px / 13px; tiles 11px labels / 14px amounts. Desktop: "Increment $1" 12.5px (was 11px), tiles stay. Both: no white box behind the number (light mode).'],
  [('phone','sheet-post','#intm .pprow','#intm .pprow, #intm .pmq'),('desk','sheet-post','#intm .pprow','#intm .pprow, #intm .pmq')],
  "html[data-theme=light] body .sheet .pprice>input:is(#zz#zz#zz,input){background:transparent!important} @media(max-width:760px){html body .sheet .pprice>span:is(#zz,span){font-size:18px!important} html body .sheet .pinc i.qk:is(#zz,i){font-size:11px!important} html body .sheet .pinc b:is(#zz,b){font-size:13px!important} html body .sheet .pmq>button small:is(#zz,small){font-size:11px!important} html body .sheet .pmq>button b:is(#zz,b), html body .sheet .pmq>button b i:is(#zz,i){font-size:14px!important}} @media(min-width:761px){html body .sheet .pinc :is(i.qf,b):is(#zz,i,b){font-size:12.5px!important}}",''),
 ('4','Deal buttons in a chat',
  ['Now: Buy for $27 / Counter / Decline 12.5px, 30px tall, three different looks (filled, outline, plain red text); History and ? 22px.',
   'New: all three 36px, 13.5px; Decline gets a soft red outline so the row reads as one set; History and ? 28px, 12px.'],
  [('phone','chat','#app .flb','#app .flr1, #app .flb'),('desk','chat','#app .flb','#app .flr1, #app .flb')],
  "html body #app .flb>.fb:is(#zz,button){height:36px!important;min-height:36px!important;font-size:13.5px!important} html body #app .flb>.fb.no:is(#zz,button){padding:0 14px!important;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--dn) 45%,transparent)!important;border-radius:18px!important} html body #app .flr1>:is(.flhb,.flq):is(#zz,button){height:28px!important;min-height:28px!important;font-size:12px!important} html body #app .flr1>.flq:is(#zz,button){width:28px!important}",''),
 ('5','Baskets, Explore filter chips',
  ['Now: Everything / For sale / Wanted 14px in 40px pills, the biggest controls on the page.',
   'New: 13px in 32px pills, like the other chips.'],
  [('phone','baskets','.bkexf','.bkexf'),('desk','baskets','.bkexf','.bkexf')],
  "html body #app .bkexf>.pill:is(#zz,button){height:32px!important;min-height:32px!important;padding:0 12px!important;font-size:13px!important}",''),
 ('6','Range chips on a basket chart (1W 1M 3M 1Y All)',
  ['Now: 11px in 21px pills, hard to tap.','New: 12px in 26px pills. On phones "Performance and market data ›" shortens to "Market data ›" so the bigger chips fit beside it.'],
  [('phone','basket-all','.pfrg','.pfv'),('desk','basket-all','.pfrg','.pfv')],
  "html body #app .pfrg>button:is(#zz,button){height:26px!important;min-height:26px!important;padding:0 8px!important;font-size:12px!important}","(()=>{if(innerWidth>760)return;const a=document.querySelector('#app .pfpl');if(!a)return;const t=[...a.childNodes].find(n=>n.nodeType==3&&n.textContent.includes('Performance'));if(t)t.textContent=t.textContent.replace('Performance and market data','Market data')})()"),
 ('7','All games: Back to Browse and the Games / Consoles / Accessories switch',
  ['Now: "Back to Browse" 13px outlined, 34px; switch 40px with the count on a second line (13px / 11px).',
   'New: "‹ Browse" as a plain 13px link; switch 34px, one line ("Games 48,150").'],
  [('phone','all-games','.bhtop','.bhtop, .seg.agkind'),('desk','all-games','.bhtop','.bhtop, .seg.agkind')],
  "html body #app .bhtop>a.btmk:is(#zz,a){border:0!important;background:none!important;box-shadow:none!important;padding:0 4px!important;height:auto!important} html body #app .seg.agkind>button:is(#zz,button){height:34px!important;min-height:34px!important;display:inline-flex!important;flex-direction:row!important;align-items:center!important;justify-content:center;gap:5px!important} html body #app .seg.agkind>button>small:is(#zz,small){display:inline!important;margin:0!important}",
  "(()=>{const a=document.querySelector('#app .bhtop>a.btmk');if(a){const t=[...a.childNodes].find(n=>n.nodeType==3&&n.textContent.trim());if(t)t.textContent='Browse'}})()"),
 ('8','Market page: Games / Hardware / All switch',
  ['Now: 12.5px in 23px buttons, small to tap.','New: 13px in 30px buttons.'],
  [('phone','market','.brbar','.brbar'),('desk','market','.brbar','.brbar')],
  "html body #app .xsw>button:is(#zz,button){height:30px!important;min-height:30px!important;padding:0 10px!important;font-size:13px!important}",''),
 ('9','Item page header (desktop): buttons and condition chips',
  ['Now: Add to a basket / Watchlist / Share 13.5px, 34px; condition chips 14px, 34px; heavier than the This market / Reviews switch next to them.',
   'New: buttons 12.5px, 30px; condition chips 13px, 30px. Phone unchanged (icons there).'],
  [('desk','item','.ghead','.gcoll, .gp.pills')],
  "@media(min-width:761px){html body #app .gcoll>button:is(#zz,button){height:30px!important;min-height:30px!important;font-size:12.5px!important;padding:0 12px!important} html body #app .gcoll>button :is(em,span):is(#zz,em,span){font-size:12.5px!important} html body #app .gp.pills .pill:is(#zz,button){height:30px!important;min-height:30px!important;font-size:13px!important;padding:0 12px!important}}",''),
]
REG=r"""(sel=>{const E=[...document.querySelectorAll(sel)].filter(e=>e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden');if(!E.length)return null;let l=1e9,t=1e9,r=-1e9,b=-1e9;E.forEach(e=>{const q=e.getBoundingClientRect();l=Math.min(l,q.left);t=Math.min(t,q.top);r=Math.max(r,q.right);b=Math.max(b,q.bottom)});return [l,t,r,b]})"""
only=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None
def shoot(pg,dev,sel,path):
    R=pg.evaluate(REG+"(%s)"%json.dumps(sel))
    if not R:return None
    l,t,r,b=R;pad=18
    if dev=='phone':x0,x1=0,390
    else:x0,x1=max(0,l-60),min(1280,r+60)
    y0=max(0,t-pad);y1=min(pg.viewport_size['height'],b+pad)
    pg.screenshot(path=path,clip={'x':x0,'y':y0,'width':x1-x0,'height':max(40,y1-y0)});return path
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for k,title,notes,views,css,js in M:
        if only and k not in only:continue
        rows=[]
        for dev,name,into,sel in views:
            route,act=P[name];ctx,pg,errs=page(br,dev=='phone',True,INIT);gfonts.use(pg)
            pg.goto(BASE+'#home');pg.wait_for_timeout(900)
            if route!='#home':go(pg,route,3000)
            if act:pg.evaluate(act);pg.wait_for_timeout(3200)
            pg.evaluate("s=>{const e=[...document.querySelectorAll(s)].find(x=>x.getClientRects().length);if(e)e.scrollIntoView({block:'center'})}",into);pg.wait_for_timeout(600)
            a=shoot(pg,dev,sel,f'/tmp/simp/font/{k}_{dev}_a.png')
            pg.evaluate(S(css))
            if js:pg.evaluate(js)
            pg.wait_for_timeout(500)
            b=shoot(pg,dev,sel,f'/tmp/simp/font/{k}_{dev}_b.png')
            print(k,dev,name,bool(a),bool(b),[e for e in errs if 'ERR_FAILED' not in e][:2]);ctx.close()
            if a and b:rows.append((dev,a,b))
        # compose: title, notes, then per device Now | New side by side (phone shots are 2x: shown at 1x 390 wide... kept at 2x for detail)
        F=lambda n,bd=False:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bd else '')+'.ttf',n)
        ims=[(d,Image.open(a),Image.open(b)) for d,a,b in rows]
        def sc(im,d):return im if d=='phone' else im.resize((im.width*2,im.height*2))
        ims=[(d,sc(a,d),sc(b,d)) for d,a,b in ims]
        W=max([a.width+b.width+60 for d,a,b in ims]+[1400]);H=40+50+34*len(notes)+sum(max(a.height,b.height)+70 for d,a,b in ims)
        o=Image.new('RGB',(W,H),'white');dr=ImageDraw.Draw(o);dr.text((20,16),f'Font {k}. {title}',fill='#c00',font=F(34,True));y=76
        for n in notes:dr.text((20,y),n,fill='#222',font=F(24));y+=34
        y+=14
        for d,a,b in ims:
            dr.text((20,y),('PHONE' if d=='phone' else 'DESKTOP')+'   Now',fill='#555',font=F(24,True));dr.text((40+a.width,y),'New',fill='#1a7a3a',font=F(24,True))
            o.paste(a,(20,y+34));o.paste(b,(40+a.width,y+34))
            dr.rectangle([19,y+33,20+a.width,y+34+a.height],outline='#bbb');dr.rectangle([39+a.width,y+33,40+a.width+b.width,y+34+b.height],outline='#bbb')
            y+=34+max(a.height,b.height)+36
        o=o.crop((0,0,W,y));o.save(f'/tmp/simp/font/Font {k}.png')
    br.close()
